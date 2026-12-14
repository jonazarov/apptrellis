# spec: TOL-08
"""Tests für plugin/tools/redact_image.py (Abnahmefaelle 1 bis 15 aus TOL-08).

Die Texterkennung wird durch eine Attrappe ersetzt (Funktion ``detect_text_boxes`` ist
austauschbar); Tests mit echtem Tesseract laufen nur, wenn pytesseract und das Programm
vorhanden sind.

Lauf: ``python -m unittest discover -s tests``
"""

from __future__ import annotations

import contextlib
import io
import struct
import sys
import tempfile
import time
import types
import unittest
from pathlib import Path
from unittest import mock

TOOLS = Path(__file__).resolve().parents[2] / "plugin" / "tools"
sys.path.insert(0, str(TOOLS))

import redact_image  # noqa: E402

try:
    from PIL import Image, ImageDraw, ImageFont  # noqa: E402
    from PIL.PngImagePlugin import PngInfo  # noqa: E402
except ImportError:  # pragma: no cover
    Image = None

needs_pillow = unittest.skipUnless(Image is not None, "Pillow nicht installiert")

W, H = 200, 100
TEXT_RECT = (20, 30, 80, 20)  # x, y, Breite, Höhe des "Textes" im Testbild
MARK = (255, 0, 0)  # Farbe des "Textes" im Testbild


def ocr_available() -> bool:
    try:
        redact_image.check_ocr_dependencies("eng")
    except redact_image.MissingDependency:
        return False
    return True


class FakeDetector:
    """Attrappe: findet einen roten Block; geschwaerzte Stellen findet sie nicht mehr."""

    def __init__(self, rects=(TEXT_RECT,), text: str = "Hallo", always: bool = False) -> None:
        self.rects = list(rects)
        self.text = text
        self.always = always
        self.calls = 0

    def __call__(self, image, lang):
        self.calls += 1
        scale = image.width / W
        found = []
        for x, y, w, h in self.rects:
            cx, cy = int((x + w / 2) * scale), int((y + h / 2) * scale)
            if not self.always and image.getpixel((cx, cy)) in ((0, 0, 0), (255, 255, 255), 0):
                continue  # geschwaerzt (oder invertiert geschwaerzt)
            found.append((int(x * scale), int(y * scale), int(w * scale), int(h * scale), self.text))
        return found


class Project:
    def __init__(self, name: str = "projekt") -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name) / name
        (self.root / "raw").mkdir(parents=True)
        self.attachments = self.root / "docs" / "01-functional" / "attachments"
        self.attachments.mkdir(parents=True)
        (self.root / "apptrellis.yaml").write_text("class: A\n", encoding="utf-8")

    def close(self) -> None:
        self._tmp.cleanup()

    def image(self, name: str = "screen.png", bg=(255, 255, 255), size=(W, H), block=TEXT_RECT, **save) -> Path:
        im = Image.new("RGB", size, bg)
        if block:
            sx = size[0] / W
            x, y, w, h = block
            ImageDraw.Draw(im).rectangle([x * sx, y * sx, (x + w) * sx - 1, (y + h) * sx - 1], fill=MARK)
        path = self.root / "raw" / name
        im.save(path, **save)
        return path

    def out(self, name: str = "screen-redacted.png") -> Path:
        return self.attachments / name


def run(*args: object, detector=None) -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = redact_image.main([str(a) for a in args], detector=detector)
    return code, out.getvalue(), err.getvalue()


def load(path: Path):
    with Image.open(path) as im:
        return im.convert("RGB")


def png_chunks(path: Path) -> list[str]:
    data = path.read_bytes()
    pos, names = 8, []
    while pos < len(data):
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        names.append(data[pos + 4:pos + 8].decode("ascii"))
        pos += 12 + length
    return names


@needs_pillow
class RedactImageTests(unittest.TestCase):
    def setUp(self) -> None:
        self.p = Project()
        self.addCleanup(self.p.close)

    def test_01_light_image_redacted(self) -> None:
        src = self.p.image()
        det = FakeDetector()
        code, out, err = run(src, detector=det)
        self.assertEqual(code, 0, out + err)
        result = load(self.p.out())
        self.assertEqual(result.size, (W, H))
        x, y, w, h = TEXT_RECT
        for px in range(x - 4, x + w + 4):  # Rechteck samt Abstand (4) ist schwarz
            for py in range(y - 4, y + h + 4):
                self.assertEqual(result.getpixel((px, py)), (0, 0, 0), (px, py))
        self.assertEqual(result.getpixel((5, 5)), (255, 255, 255))
        self.assertEqual(result.getpixel((150, 80)), (255, 255, 255))
        self.assertNotIn(MARK, [c for _n, c in result.getcolors(maxcolors=10)])
        self.assertIn("Verifikation: bestanden", out)
        self.assertIn("Prüfe das Ergebnis selbst", out)

    def test_02_dark_surface(self) -> None:
        src = self.p.image("dunkel.png", bg=(20, 20, 20))
        code, out, err = run(src, detector=FakeDetector())
        self.assertEqual(code, 0, out + err)
        result = load(self.p.out("dunkel-redacted.png"))
        self.assertEqual(result.getpixel((50, 40)), (0, 0, 0))
        self.assertEqual(result.getpixel((150, 80)), (20, 20, 20))

    def test_all_four_passes_are_used(self) -> None:
        det = FakeDetector()
        code, out, _ = run(self.p.image(), detector=det)
        self.assertEqual(code, 0)
        for name in ("Originalgröße", "doppelte Größe", "Graustufen", "invertiert"):
            self.assertIn(f"Durchlauf {name}", out)
        self.assertGreaterEqual(det.calls, 8)  # 4 Durchläufe plus Verifikation

    def test_04_text_scaled_pass_maps_back(self) -> None:
        # Erkennung im doppelt grossen Bild liefert Rechtecke in dessen Koordinaten
        src = self.p.image()
        seen_sizes = []

        def only_double(image, lang):
            seen_sizes.append(image.size)
            if image.width == 2 * W:
                return FakeDetector()(image, lang)
            return []

        code, _, err = run(src, detector=only_double)
        self.assertEqual(code, 0, err)
        self.assertIn((2 * W, 2 * H), seen_sizes)
        self.assertEqual(load(self.p.out()).getpixel((60, 40)), (0, 0, 0))

    def test_05_no_metadata_in_output(self) -> None:
        info = PngInfo()
        info.add_text("Author", "Erika Musterfrau")
        info.add_text("Description", "Geheim")
        src = self.p.image(pnginfo=info)
        self.assertIn("tEXt", png_chunks(src))
        code, _, err = run(src, detector=FakeDetector())
        self.assertEqual(code, 0, err)
        chunks = png_chunks(self.p.out())
        self.assertLessEqual(set(chunks), {"IHDR", "PLTE", "IDAT", "IEND"}, chunks)
        self.assertNotIn(b"Musterfrau", self.p.out().read_bytes())

    def test_05b_jpeg_with_exif_becomes_clean_png(self) -> None:
        exif = Image.Exif()
        exif[0x013B] = "Erika Musterfrau"  # Artist
        src = self.p.image("foto.jpg", exif=exif)
        code, _, err = run(src, detector=FakeDetector())
        self.assertEqual(code, 0, err)
        out = self.p.out("foto-redacted.png")
        self.assertNotIn(b"Musterfrau", out.read_bytes())
        with Image.open(out) as im:
            self.assertEqual(im.format, "PNG")
        self.assertLessEqual(set(png_chunks(out)), {"IHDR", "PLTE", "IDAT", "IEND"})

    def test_06_solid_rectangles_no_blur(self) -> None:
        im = Image.new("RGB", (W, H))
        px = im.load()
        for x in range(W):
            for y in range(H):
                px[x, y] = ((x * 37 + y * 11) % 256, (x * 13) % 256, (y * 29) % 256)  # unruhiges Muster
        ImageDraw.Draw(im).rectangle([20, 30, 99, 49], fill=MARK)
        src = self.p.root / "raw" / "muster.png"
        im.save(src)
        code, _, err = run(src, "--padding", 6, detector=FakeDetector())
        self.assertEqual(code, 0, err)
        out = load(self.p.out("muster-redacted.png"))
        region = {out.getpixel((x, y)) for x in range(14, 106) for y in range(24, 56)}
        self.assertEqual(region, {(0, 0, 0)})
        # ausserhalb unverändert (Pixel direkt neben dem Abstand)
        self.assertEqual(out.getpixel((13, 40)), im.getpixel((13, 40)))
        self.assertEqual(out.getpixel((106, 40)), im.getpixel((106, 40)))

    def test_07_image_without_text(self) -> None:
        src = self.p.image(block=None)
        code, out, err = run(src, detector=FakeDetector(rects=()))
        self.assertEqual(code, 1)
        self.assertFalse(self.p.out().exists())
        self.assertIn("keine Texte erkannt", out)
        code, out, _ = run(src, "--force", detector=FakeDetector(rects=()))
        self.assertEqual(code, 1)  # Verdacht bleibt, Datei nur mit --force
        self.assertTrue(self.p.out().exists())

    def test_08_remaining_text_after_retouch(self) -> None:
        src = self.p.image()
        det = FakeDetector(always=True)
        code, out, _ = run(src, detector=det)
        self.assertEqual(code, 1)
        self.assertTrue(self.p.out().exists())  # wird dennoch geschrieben
        self.assertIn("NICHT bestanden", out)
        self.assertIn("nicht", out.split("NICHT bestanden")[1])
        # 4 Durchläufe + 3 Verifikationen (zweimal nachgeschwaerzt) zu je 4 Durchlaeufen
        self.assertEqual(det.calls, 4 + 3 * 4)

    def test_08b_no_verify(self) -> None:
        det = FakeDetector(always=True)
        code, out, _ = run(self.p.image(), "--no-verify", detector=det)
        self.assertEqual(code, 0)
        self.assertEqual(det.calls, 4)
        self.assertIn("übersprungen", out)

    def test_09_extra_box(self) -> None:
        src = self.p.image()
        code, out, err = run(src, "--extra-box", "150,60,30,20", "--extra-box", "5,5,10,10",
                             detector=FakeDetector())
        self.assertEqual(code, 0, err)
        result = load(self.p.out())
        self.assertEqual(result.getpixel((160, 70)), (0, 0, 0))
        self.assertEqual(result.getpixel((8, 8)), (0, 0, 0))
        self.assertEqual(result.getpixel((100, 90)), (255, 255, 255))
        self.assertIn("Zusätzliche Rechtecke (--extra-box): 2", out)

    def test_09b_invalid_extra_box(self) -> None:
        code, _, err = run(self.p.image(), "--extra-box", "1,2,3", detector=FakeDetector())
        self.assertEqual(code, 2)
        code, _, _ = run(self.p.image(), "--extra-box", "a,b,c,d", detector=FakeDetector())
        self.assertEqual(code, 2)

    def test_10_path_rules(self) -> None:
        outside = self.p.root / "bilder"
        outside.mkdir()
        im = Image.new("RGB", (W, H), "white")
        f = outside / "x.png"
        im.save(f)
        self.assertEqual(run(f, detector=FakeDetector())[0], 3)
        src = self.p.image()
        self.assertEqual(run(src, "--out", self.p.root / "raw" / "x.png", detector=FakeDetector())[0], 3)
        self.assertEqual(run(src, "--out", self.p.root / "elsewhere.png", detector=FakeDetector())[0], 3)
        self.assertFalse(self.p.out().exists())

    def test_11_output_exists(self) -> None:
        src = self.p.image()
        self.assertEqual(run(src, detector=FakeDetector())[0], 0)
        before = self.p.out().read_bytes()
        code, _, err = run(src, detector=FakeDetector())
        self.assertEqual(code, 4)
        self.assertEqual(self.p.out().read_bytes(), before)
        self.assertEqual(run(src, "--force", detector=FakeDetector())[0], 0)

    def test_12_pillow_missing(self) -> None:
        src = self.p.image()
        with mock.patch.dict(sys.modules, {"PIL": None, "PIL.Image": None}):
            code, out, err = run(src, detector=FakeDetector())
        self.assertEqual(code, 5)
        self.assertIn("setup", err)
        self.assertFalse(self.p.out().exists())

    def test_12b_pytesseract_missing(self) -> None:
        src = self.p.image()
        with mock.patch.dict(sys.modules, {"pytesseract": None}):
            code, out, err = run(src)
        self.assertEqual(code, 5)
        self.assertIn("pytesseract", err)
        self.assertIn("setup", err)
        self.assertFalse(self.p.out().exists())

    def test_12c_tesseract_program_missing(self) -> None:
        class NotFound(Exception):
            pass

        def version():
            raise NotFound("tesseract is not installed")

        fake = types.ModuleType("pytesseract")
        fake.TesseractNotFoundError = NotFound
        fake.get_tesseract_version = version
        fake.pytesseract = types.SimpleNamespace(tesseract_cmd="tesseract-gibt-es-nicht")
        src = self.p.image()
        with mock.patch.dict(sys.modules, {"pytesseract": fake}):
            code, _, err = run(src)
        self.assertEqual(code, 5)
        self.assertIn("Tesseract", err)
        self.assertIn("setup", err)

    def test_12d_missing_language_data(self) -> None:
        fake = types.ModuleType("pytesseract")
        fake.get_tesseract_version = lambda: "5.0"
        fake.get_languages = lambda config="": ["eng"]
        fake.pytesseract = types.SimpleNamespace(tesseract_cmd=sys.executable)
        with mock.patch.dict(sys.modules, {"pytesseract": fake}):
            code, _, err = run(self.p.image())
        self.assertEqual(code, 5)
        self.assertIn("deu", err)

    def test_13_report_and_console_have_no_recognized_text(self) -> None:
        det = FakeDetector(text="Geheimwort")
        code, out, err = run(self.p.image(), detector=det)
        self.assertEqual(code, 0)
        self.assertNotIn("Geheimwort", out + err)

    def test_14_paths_with_spaces_and_umlauts(self) -> None:
        q = Project("Projekt Müller äöü")
        self.addCleanup(q.close)
        src = q.image("Bildschirm Übersicht.png")
        code, out, err = run(src, detector=FakeDetector())
        self.assertEqual(code, 0, err)
        self.assertTrue(q.out("Bildschirm Übersicht-redacted.png").is_file())

    def test_15_large_image_in_reasonable_time(self) -> None:
        src = self.p.image("gross.png", size=(3840, 2160), bg=(240, 240, 240))
        det = FakeDetector()
        start = time.monotonic()
        code, out, err = run(src, detector=det)
        self.assertEqual(code, 0, out + err)
        self.assertLess(time.monotonic() - start, 60)
        self.assertEqual(load(self.p.out("gross-redacted.png")).size, (3840, 2160))

    def test_unknown_extension_and_missing_file(self) -> None:
        f = self.p.root / "raw" / "x.gif"
        f.write_bytes(b"GIF89a")
        self.assertEqual(run(f, detector=FakeDetector())[0], 2)
        self.assertEqual(run(self.p.root / "raw" / "fehlt.png", detector=FakeDetector())[0], 2)

    def test_original_stays_untouched(self) -> None:
        src = self.p.image()
        before = src.read_bytes()
        run(src, detector=FakeDetector())
        self.assertEqual(src.read_bytes(), before)

    def test_swappable_detector_name(self) -> None:
        self.assertTrue(callable(redact_image.detect_text_boxes))


@needs_pillow
@unittest.skipUnless(Image is not None and ocr_available(), "pytesseract oder Tesseract nicht installiert")
class RealOcrTests(unittest.TestCase):
    """Abnahmefaelle 1 und 7 mit echter Texterkennung (nur mit Tesseract)."""

    def setUp(self) -> None:
        self.p = Project()
        self.addCleanup(self.p.close)

    def test_01_real_ocr_light_image(self) -> None:
        import pytesseract

        im = Image.new("RGB", (900, 300), "white")
        font = ImageFont.load_default(size=32)
        d = ImageDraw.Draw(im)
        d.text((30, 30), "Rechnung Nummer 4711", fill="black", font=font)
        d.text((30, 120), "Kunde Beispielmann", fill="black", font=font)
        src = self.p.root / "raw" / "echt.png"
        im.save(src)
        code, out, err = run(src)
        self.assertIn(code, (0, 1), out + err)
        result = load(self.p.out("echt-redacted.png"))
        words = pytesseract.image_to_string(result, lang="eng").split()
        self.assertFalse([w for w in words if len(w) >= 3 and w.isalnum()], words)


if __name__ == "__main__":
    unittest.main()
