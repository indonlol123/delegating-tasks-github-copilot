"""Antarmuka baris perintah penyusun brief delegasi."""

import argparse
import sys

from .brief import BriefDelegasi, susun_brief


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="delegasi-copilot")
    sub = parser.add_subparsers(dest="perintah", required=True)

    brief = sub.add_parser("brief", help="susun brief delegasi tugas")
    brief.add_argument("--tujuan", required=True)
    brief.add_argument("--konteks", default="")
    brief.add_argument("--batasan", action="append", default=[])
    brief.add_argument("--berhenti", action="append", default=[])
    brief.add_argument("--selesai", action="append", default=[])

    args = parser.parse_args(argv)
    data = BriefDelegasi(
        tujuan=args.tujuan,
        konteks=args.konteks,
        batasan=args.batasan,
        kondisi_berhenti=args.berhenti,
        kriteria_selesai=args.selesai,
    )
    for masalah in data.validasi():
        print(f"peringatan: {masalah}", file=sys.stderr)
    print(susun_brief(data))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
