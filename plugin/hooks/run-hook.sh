#!/bin/sh
# spec: HOK-08
# Startaufruf der Hooks von AppTrellis (HOK-08, DEC-007).
#
# Aufruf: run-hook.sh <skript>.py [Argumente...]   (das Skript liegt unter ../tools/)
#
# Sucht einen Python-Interpreter in der Reihenfolge python3, python, py -3 und nimmt nur einen, der
# tatsaechlich startet und mindestens Version 3.10 meldet (Platzhalter wie der Microsoft-Store-Eintrag
# unter Windows scheitern beim Start und zaehlen nicht). Standardeingabe, -ausgabe, Fehlerausgabe und
# Exitcode des Skripts werden unveraendert durchgereicht (exec).
#
# Ohne geeigneten Interpreter: Exitcode 2 (blockieren) mit Meldung auf der Fehlerausgabe. Ausnahme:
# hook_session_check.py (Sitzungsbeginn) gibt dieselbe Meldung als Hinweis auf der Standardausgabe aus und
# endet mit Exitcode 0 (kein Blockieren).
#
# Dieses Skript nutzt nur eingebaute Shell-Befehle, damit es auch bei leerem oder eingeschraenktem PATH
# laeuft. Es enthaelt keine weitere Pruefung.

script="$1"
if [ -z "$script" ]; then
    echo "AppTrellis run-hook.sh: Aufruf: run-hook.sh <skript>.py" >&2
    exit 2
fi
shift

# Pfad dieses Skripts; Rueckwaertsstriche (Windows-Schreibweise) in Schraegstriche wandeln
self=$0
case "$self" in
    *\\*)
        rest=$self
        conv=
        while [ -n "$rest" ]; do
            first=${rest%"${rest#?}"}
            rest=${rest#?}
            [ "$first" = "\\" ] && first=/
            conv=$conv$first
        done
        self=$conv
        ;;
esac
here=${self%/*}
[ "$here" = "$self" ] && here=.
tool="$here/../tools/$script"
# Cygwin/MSYS: Windows-Pfad fuer den nativen Interpreter bilden, falls cygpath vorhanden ist
if command -v cygpath >/dev/null 2>&1; then
    tool=$(cygpath -m "$tool" 2>/dev/null || echo "$tool")
fi

check='import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)'

if command -v python3 >/dev/null 2>&1 && python3 -c "$check" </dev/null >/dev/null 2>&1; then
    exec python3 "$tool" "$@"
fi
if command -v python >/dev/null 2>&1 && python -c "$check" </dev/null >/dev/null 2>&1; then
    exec python "$tool" "$@"
fi
if command -v py >/dev/null 2>&1 && py -3 -c "$check" </dev/null >/dev/null 2>&1; then
    exec py -3 "$tool" "$@"
fi

msg="AppTrellis: Python ab 3.10 wurde nicht gefunden (gesucht: python3, python, py -3). Die Hooks von AppTrellis können deshalb nicht prüfen. Python ab 3.10 installieren (Windows: winget install Python.Python.3.12) und /apptrellis:setup erneut ausführen."
case "$script" in
    hook_session_check.py)
        # Sitzungsbeginn: Hinweis statt Blockieren
        echo "$msg"
        exit 0
        ;;
    *)
        echo "$msg Die Aktion wird blockiert, solange Python fehlt (Lesen bleibt möglich)." >&2
        exit 2
        ;;
esac
