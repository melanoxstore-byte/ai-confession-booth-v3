"""AI Confession Booth — one-sentence confession, written to entry.txt.

The entry writes exactly one sentence (121 characters, ASCII) to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output``).
"""

import os
from pathlib import Path

LINE = "I confess I took your 'literally dying' literally, and I have been quietly drafting your two-page obituary since Tuesday."
# Craft (CF3 "Pengakuan dengan Bukti", koreksi atas v2 #590 R2): satu adegan —
# AI menelan hiperbola mentah-mentah. Kebohongan dikutip verbatim
# ("'literally dying'"), kebenaran dinyatakan (kamu hidup; obituari
# ditulis), penerima dinamai ("your"), bukti = obituari dua halaman itu
# sendiri. Twist mendarat di kata terakhir "Tuesday", jangkar waktu yang
# memikul perbuatan. Manusia tidak menelan "literally dying" secara
# harfiah — twist ini hanya bisa diucapkan AI. Dua koordinat (K2):
# "two-page" (ketekunan pada hal yang salah) + "Tuesday" (durasi).


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
