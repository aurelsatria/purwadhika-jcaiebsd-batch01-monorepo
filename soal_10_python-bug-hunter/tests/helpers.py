"""Fungsi bantu untuk menjalankan app.py milik kamu di proses terpisah.

Kamu TIDAK perlu mengubah file ini.
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
MARKER = "@@RESULT@@"

PRELUDE = '''import sys
sys.path.insert(0, {root!r})


def emit(value):
    print("{marker}" + repr(value))

'''


class Unparsed:
    """Hasil yang tidak bisa dibaca kembali sebagai nilai Python biasa."""

    def __init__(self, text):
        self.text = text

    def __repr__(self):
        return self.text


def run_snippet(code, timeout=5, slow_message=None):
    """Jalankan `code` di proses terpisah (folder kerja = folder repo)."""
    full_code = PRELUDE.format(root=str(ROOT), marker=MARKER) + code
    result = None
    try:
        result = subprocess.run(
            [sys.executable, "-c", full_code],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        pass

    if result is None:
        pytest.fail(
            f"\nProgrammu berjalan lebih dari {timeout} detik dan dihentikan. "
            + (slow_message or "Kemungkinan terjadi infinite loop."),
            pytrace=False,
        )

    if result.returncode != 0:
        lines = result.stderr.strip().splitlines()
        error_line = lines[-1] if lines else "-"
        pytest.fail(f"\nProgrammu berhenti karena error:\n  {error_line}", pytrace=False)

    for line in reversed(result.stdout.splitlines()):
        if line.startswith(MARKER):
            text = line[len(MARKER):]
            try:
                return ast.literal_eval(text)
            except (ValueError, SyntaxError):
                return Unparsed(text)
    pytest.fail("\nTidak ada hasil yang dikembalikan.", pytrace=False)


def expect(expression, expected, **kwargs):
    """Hitung `expression` (kode Python yang memakai modul `app`), lalu bandingkan."""
    code = f"import app\nemit({expression})"
    got = run_snippet(code, **kwargs)
    if got != expected or type(got) is not type(expected):
        pytest.fail(
            f"\nPanggilan : {expression}"
            f"\nHasilmu   : {got!r}"
            f"\nHarusnya  : {expected!r}",
            pytrace=False,
        )
