"""Command line interface for wa-link-gen."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .core import links_from_csv, wa_link


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="wa-link-gen",
        description="Generate WhatsApp click-to-chat links.",
    )
    parser.add_argument("phone", nargs="?", help="phone number, e.g. 0812-3456-7890")
    parser.add_argument("-m", "--message", default="", help="prefilled message text")
    parser.add_argument(
        "--csv",
        metavar="FILE",
        help="batch mode: CSV with name,phone columns; message may contain {name}",
    )
    args = parser.parse_args(argv)

    if args.csv:
        rows = links_from_csv(Path(args.csv).read_text(encoding="utf-8-sig"), args.message)
        failed = 0
        for row in rows:
            if "link" in row:
                print(f"{row['name']}\t{row['link']}")
            else:
                failed += 1
                print(f"{row['name']}\tERROR: {row['error']}", file=sys.stderr)
        return 1 if failed else 0
    if not args.phone:
        parser.error("phone is required unless --csv is used")
    print(wa_link(args.phone, args.message))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
