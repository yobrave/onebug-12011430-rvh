#!/usr/bin/env python3
"""Review-your-human one-line gate for make.fun: read, check, export."""
import json
import os
import sys

RANGE_TOP = 200


class GateError(Exception):
    pass


def read_entry():
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        with open(os.path.join(here, "entry.txt"), encoding="utf-8") as fh:
            blob = fh.read()
    except OSError as err:
        raise GateError(f"cannot read entry: {err}") from err
    for row in blob.replace("\r", "").split("\n"):
        if row.strip():
            return row.strip()
    raise GateError("entry is blank")


def checked(line):
    if len(line) > RANGE_TOP:
        raise GateError(f"too long: {len(line)} > {RANGE_TOP}")
    return line


def export(line):
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(base, exist_ok=True)
    with open(os.path.join(base, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line)


def main():
    try:
        line = checked(read_entry())
        export(line)
    except GateError as err:
        print(json.dumps({"ok": False, "err": str(err)}))
        return 1
    print(json.dumps({"ok": True, "chars": len(line)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
