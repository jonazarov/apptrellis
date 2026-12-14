#!/usr/bin/env python3
# spec: TOL-08
"""redact_image.py - Text in Bildern unkenntlich machen (TOL-08).

Macht in einem Screenshot aus ``raw/`` den gesamten erkennbaren Text unkenntlich
(lokale Texterkennung, vollflächige Schwärzung) und legt das Ergebnis als PNG unter
``docs/01-functional/attachments/`` ab.

Aufruf::

    python redact_image.py <Bild> [--lang deu+eng] [--padding 4] [--extra-box x,y,w,h]...
                           [--out <Zieldatei>] [--force] [--no-verify]

Exitcodes: 0 Ergebnis erstellt, Verifikation ohne Rest; 1 Verifikation mit Rest oder
keine Texte erkannt (Ausgabe dann nur mit --force; bei Rest wird sie geschrieben);
2 Aufruf- oder Lesefehler; 3 Pfadregel verletzt; 4 Ausgabedatei existiert;
5 Abhängigkeit fehlt (Pillow, pytesseract oder Programm Tesseract).

Voraussetzungen: Pillow, pytesseract, Programm Tesseract mit den Sprachdaten der
gewählten Sprachen. Die Texterkennung steckt in ``detect_text_boxes`` und ist austauschbar.
"""
from __future__ import annotations

import argparse
import math
import os
import sys
from pathlib import Path
from typing import Any, Callable

IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff", ".webp"}
ATTACHMENTS = Path("docs") / "01-functional" / "attachments"
HINT_SETUP = "Bitte /apptrellis:setup ausführen."
FILL = (0, 0, 0)
MIN_WORD_CHARS = 3
MAX_RETOUCH = 2  # Nachschwärzen nach der Verifikation: höchstens zweimal

# Ein erkanntes Wort: (x, y, Breite, Höhe, Text). Der Text dient nur der Verifikation
# und wird nie ausgegeben.
Detected = tuple[int, int, int, int, str]
Detector = Callable[[Any, str], list[Detected]]
Rect = tuple[int, int, int, int]  # x, y, Breite, Höhe

HINT_REVIEW = (
    "Prüfe das Ergebnis selbst, bevor das Modell es sieht. Text, den die Erkennung nicht findet "
    "(z.B. sehr kleine, verzerrte oder stark verzierte Schrift, Grafiken mit Text), bleibt sichtbar."
)


class ToolError(Exception):
    """Aufruf- oder Lesefehler (Exitcode 2)."""


class MissingDependency(Exception):
    """Abhängigkeit fehlt (Exitcode 5)."""


# ---------------------------------------------------------------------------
# Pfade
# ---------------------------------------------------------------------------


def find_project_root(start: Path) -> Path:
    for d in [start, *start.parents]:
        if (d / "apptrellis.yaml").is_file():
            return d
    return Path.cwd()


def is_under(path: Path, base: Path) -> bool:
    p = os.path.normcase(str(path.resolve()))
    b = os.path.normcase(str(base.resolve()))
    return p == b or p.startswith(b.rstrip("\\/") + os.sep)


# ---------------------------------------------------------------------------
# Texterkennung (austauschbar)
# ---------------------------------------------------------------------------


def _find_tesseract(pytesseract: Any) -> None:
    """Unter Windows liegt Tesseract oft nicht im PATH; Standardordner versuchen."""
    import shutil

    if shutil.which(pytesseract.pytesseract.tesseract_cmd):
        return
    for candidate in (
        Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "Tesseract-OCR" / "tesseract.exe",
        Path(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")) / "Tesseract-OCR" / "tesseract.exe",
        Path(os.environ.get("LOCALAPPDATA", r"C:\nicht-gesetzt")) / "Programs" / "Tesseract-OCR" / "tesseract.exe",
    ):
        if candidate.is_file():
            pytesseract.pytesseract.tesseract_cmd = str(candidate)
            return


def check_ocr_dependencies(lang: str) -> None:
    """Prüft pytesseract, das Programm Tesseract und die Sprachdaten (sonst MissingDependency)."""
    try:
        import pytesseract  # type: ignore[import-not-found]
    except ImportError as exc:
        raise MissingDependency("Zusatzpaket pytesseract fehlt. " + HINT_SETUP) from exc
    try:
        _find_tesseract(pytesseract)
        pytesseract.get_tesseract_version()
    except Exception as exc:  # noqa: BLE001 - TesseractNotFoundError u.a.
        raise MissingDependency("Das Programm Tesseract wurde nicht gefunden. " + HINT_SETUP) from exc
    try:
        available = set(pytesseract.get_languages(config=""))
    except Exception:  # noqa: BLE001 - Sprachliste nicht lesbar: erst die Erkennung zeigt es
        return
    missing = [code for code in lang.split("+") if code and code not in available]
    if missing:
        raise MissingDependency(f"Sprachdaten für Tesseract fehlen: {', '.join(missing)}. " + HINT_SETUP)


def detect_text_boxes(image: Any, lang: str) -> list[Detected]:
    """Texterkennung mit Tesseract: jedes erkannte Wort, unabhängig von der Konfidenz."""
    import pytesseract  # type: ignore[import-not-found]

    data = pytesseract.image_to_data(image, lang=lang, output_type=pytesseract.Output.DICT)
    found: list[Detected] = []
    for i, text in enumerate(data["text"]):
        if text is None or not str(text).strip():
            continue
        w, h = int(data["width"][i]), int(data["height"][i])
        if w <= 0 or h <= 0:
            continue
        found.append((int(data["left"][i]), int(data["top"][i]), w, h, str(text)))
    return found


# ---------------------------------------------------------------------------
# Vorverarbeitung, Schwärzung
# ---------------------------------------------------------------------------


def preprocessing_passes(Image: Any, ImageOps: Any) -> list[tuple[str, Callable[[Any], tuple[Any, float]]]]:
    """Durchläufe mit unterschiedlicher Vorverarbeitung (Name, Funktion -> (Bild, Maßstab))."""
    return [
        ("Originalgröße", lambda im: (im, 1.0)),
        ("doppelte Größe", lambda im: (im.resize((im.width * 2, im.height * 2), Image.LANCZOS), 2.0)),
        ("Graustufen", lambda im: (ImageOps.autocontrast(im.convert("L")), 1.0)),
        ("invertiert", lambda im: (ImageOps.invert(im), 1.0)),
    ]


def detect_all_passes(
    image: Any, detect: Detector, lang: str, passes: list[tuple[str, Callable[[Any], tuple[Any, float]]]]
) -> list[tuple[str, list[Detected]]]:
    """Führt die Erkennung je Durchlauf aus; Rechtecke werden auf die Originalgröße zurückgerechnet."""
    result: list[tuple[str, list[Detected]]] = []
    for name, prep in passes:
        pre, scale = prep(image)
        boxes: list[Detected] = []
        for x, y, w, h, text in detect(pre, lang):
            x0, y0 = math.floor(x / scale), math.floor(y / scale)
            x1, y1 = math.ceil((x + w) / scale), math.ceil((y + h) / scale)
            boxes.append((x0, y0, max(1, x1 - x0), max(1, y1 - y0), text))
        result.append((name, boxes))
    return result


def padded(rect: Rect, padding: int, size: tuple[int, int]) -> tuple[int, int, int, int]:
    """Rechteck mit Abstand, begrenzt aufs Bild; Rückgabe (x0, y0, x1, y1), x1/y1 exklusiv."""
    x, y, w, h = rect
    return (max(0, x - padding), max(0, y - padding),
            min(size[0], x + w + padding), min(size[1], y + h + padding))


def fill_rects(image: Any, ImageDraw: Any, rects: list[Rect], padding: int) -> list[tuple[int, int, int, int]]:
    """Füllt die Rechtecke vollflächig mit einer Farbe (kein Weichzeichnen, kein Verpixeln)."""
    draw = ImageDraw.Draw(image)
    done = []
    for r in rects:
        x0, y0, x1, y1 = padded(r, padding, image.size)
        if x1 > x0 and y1 > y0:
            draw.rectangle([x0, y0, x1 - 1, y1 - 1], fill=FILL)
            done.append((x0, y0, x1, y1))
    return done


def covered_fraction(Image: Any, ImageDraw: Any, size: tuple[int, int], areas: list[tuple[int, int, int, int]]) -> float:
    mask = Image.new("L", size, 0)
    d = ImageDraw.Draw(mask)
    for x0, y0, x1, y1 in areas:
        d.rectangle([x0, y0, x1 - 1, y1 - 1], fill=255)
    return mask.histogram()[255] / float(size[0] * size[1])


def readable_words(found: list[Detected]) -> list[Detected]:
    return [d for d in found if sum(ch.isalnum() for ch in d[4]) >= MIN_WORD_CHARS]


def parse_extra_box(text: str) -> Rect:
    try:
        parts = [int(p) for p in text.split(",")]
    except ValueError as exc:
        raise ToolError(f"--extra-box erwartet x,y,w,h als ganze Zahlen: {text!r}") from exc
    if len(parts) != 4 or parts[2] <= 0 or parts[3] <= 0:
        raise ToolError(f"--extra-box erwartet x,y,w,h mit positiver Breite und Höhe: {text!r}")
    return parts[0], parts[1], parts[2], parts[3]


def redact(
    image: Any,
    detect: Detector,
    lang: str,
    padding: int,
    extra: list[Rect],
    verify: bool,
    modules: tuple[Any, Any, Any],
) -> dict[str, Any]:
    """Schwärzt das Bild (verändert es) und liefert die Zahlen für den Bericht."""
    Image, ImageDraw, ImageOps = modules
    passes = preprocessing_passes(Image, ImageOps)
    per_pass = detect_all_passes(image, detect, lang, passes)
    rects: list[Rect] = [(x, y, w, h) for _n, boxes in per_pass for x, y, w, h, _t in boxes]
    detected_any = bool(rects)
    rects.extend(extra)
    areas = fill_rects(image, ImageDraw, rects, padding)
    result: dict[str, Any] = {
        "per_pass": [(name, len(boxes)) for name, boxes in per_pass],
        "extra": len(extra),
        "detected_any": detected_any,
        "retouches": 0,
        "remaining": 0,
        "verified": verify,
    }
    if verify:
        for attempt in range(MAX_RETOUCH + 1):
            rest = readable_words([d for _n, boxes in detect_all_passes(image, detect, lang, passes) for d in boxes])
            result["remaining"] = len(rest)
            if not rest:
                break
            if attempt < MAX_RETOUCH:
                areas.extend(fill_rects(image, ImageDraw, [(x, y, w, h) for x, y, w, h, _t in rest], padding))
                result["retouches"] += 1
    result["fraction"] = covered_fraction(Image, ImageDraw, image.size, areas) if areas else 0.0
    return result


def format_report(res: dict[str, Any]) -> str:
    lines = [f"Durchlauf {name}: {n} Rechtecke geschwärzt" for name, n in res["per_pass"]]
    if res["extra"]:
        lines.append(f"Zusätzliche Rechtecke (--extra-box): {res['extra']}")
    lines.append(f"Geschwärzter Flächenanteil: {100.0 * res['fraction']:.1f} %")
    if not res["verified"]:
        lines.append("Verifikation: übersprungen (--no-verify)")
    elif res["remaining"] == 0:
        lines.append(f"Verifikation: bestanden (Nachschwärzungen: {res['retouches']})")
    else:
        lines.append(
            f"Verifikation: NICHT bestanden, {res['remaining']} Wörter noch erkennbar "
            "(nach Nachschwärzung). Zeige das Bild dem Modell nicht."
        )
    if not res["detected_any"]:
        lines.append("Warnung: Es wurden keine Texte erkannt (Verdacht). Zeige das Bild dem Modell nicht.")
    lines.append(HINT_REVIEW)
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Hauptablauf
# ---------------------------------------------------------------------------


def _rel(path: Path, root: Path) -> str:
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return path.as_posix()


def _use_utf8() -> None:
    """Ausgabe auf UTF-8 umstellen (Windows-Konsolen), nur wenn möglich."""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except (ValueError, OSError):
                pass


def main(argv: list[str] | None = None, detector: Detector | None = None) -> int:
    _use_utf8()
    parser = argparse.ArgumentParser(prog="redact_image.py", description="Text in Bildern unkenntlich machen.")
    parser.add_argument("image")
    parser.add_argument("--lang", default="deu+eng")
    parser.add_argument("--padding", type=int, default=4)
    parser.add_argument("--extra-box", action="append", default=[], metavar="x,y,w,h")
    parser.add_argument("--out")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--no-verify", action="store_true")
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return 2 if exc.code not in (0, None) else 0

    source = Path(args.image)
    root = find_project_root(source.resolve().parent)
    raw = root / "raw"
    attachments = root / ATTACHMENTS
    out_path = Path(args.out) if args.out else attachments / f"{source.stem}-redacted.png"

    # 1. Pfadregeln
    problems = []
    if not is_under(source, raw):
        problems.append("Das Bild liegt nicht unter raw/.")
    if is_under(out_path, raw):
        problems.append("Die Ausgabe darf nicht unter raw/ liegen.")
    elif not is_under(out_path, attachments):
        problems.append("Die Ausgabe muss unter docs/01-functional/attachments/ liegen.")
    if problems:
        print("Fehler: " + " ".join(problems), file=sys.stderr)
        return 3
    try:
        if not source.is_file():
            raise ToolError(f"Bild nicht gefunden: {source}")
        if source.suffix.lower() not in IMAGE_SUFFIXES:
            raise ToolError(f"Unbekannte Dateiendung: {source.suffix or '(keine)'}")
        if args.padding < 0:
            raise ToolError("--padding darf nicht negativ sein.")
        extra = [parse_extra_box(b) for b in args.extra_box]
    except ToolError as exc:
        print(f"Fehler: {exc}", file=sys.stderr)
        return 2

    # 2. Abhängigkeiten
    try:
        from PIL import Image, ImageDraw, ImageOps  # type: ignore[import-not-found]
    except ImportError:
        print("Fehler: Zusatzpaket Pillow fehlt. " + HINT_SETUP, file=sys.stderr)
        return 5
    detect = detector
    if detect is None:
        try:
            check_ocr_dependencies(args.lang)
        except MissingDependency as exc:
            print(f"Fehler: {exc}", file=sys.stderr)
            return 5
        detect = detect_text_boxes

    if out_path.exists() and not args.force:
        print(f"Fehler: Die Ausgabedatei existiert bereits ({_rel(out_path, root)}). Mit --force überschreiben.",
              file=sys.stderr)
        return 4

    # 3. Schwärzen
    try:
        with Image.open(source) as opened:
            image = ImageOps.exif_transpose(opened).convert("RGB")
    except Exception as exc:  # noqa: BLE001 - Pillow wirft verschiedene Fehler
        print(f"Fehler: Bild nicht lesbar ({type(exc).__name__}).", file=sys.stderr)
        return 2
    try:
        res = redact(image, detect, args.lang, args.padding, extra, not args.no_verify, (Image, ImageDraw, ImageOps))
    except Exception as exc:  # noqa: BLE001 - Fehler der Erkennung
        print(f"Fehler: Texterkennung fehlgeschlagen ({type(exc).__name__}).", file=sys.stderr)
        return 2

    suspicious = not res["detected_any"]
    leftover = res["verified"] and res["remaining"] > 0
    write = not suspicious or args.force
    if write:
        # Ohne Metadaten: frisches Bild aus den Pixeln, nichts aus der Quelle wird übernommen
        clean = Image.new("RGB", image.size)
        clean.paste(image)
        try:
            out_path.parent.mkdir(parents=True, exist_ok=True)
            tmp = out_path.with_name(out_path.stem + ".redact-tmp.png")
            clean.save(tmp, format="PNG")
            os.replace(tmp, out_path)
        except OSError as exc:
            print(f"Fehler: Ausgabe nicht schreibbar ({exc.strerror or type(exc).__name__}).", file=sys.stderr)
            return 2
    print(format_report(res))
    if write:
        print(f"Ausgabe: {_rel(out_path, root)}")
    else:
        print("Es wurde keine Ausgabe geschrieben (mit --force erzwingen).")
    return 1 if (suspicious or leftover) else 0


if __name__ == "__main__":
    sys.exit(main())
