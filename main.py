"""Count added and removed lines per destination in ordinary Git text diffs. Binary files and quoted paths are skipped."""
import argparse
import json
import sys


def transform(text):
    import re
    out = {}
    current = None
    active = False
    for line in text.splitlines():
        if line.startswith("diff --git "):
            match = re.fullmatch(r"diff --git a/.*? b/(.+)", line)
            current = match.group(1) if match else None
            active = False
        elif current and line.startswith("@@ "):
            active = True
            out.setdefault(current, {"added":0, "removed":0})
        elif active and line.startswith(("+", "-")):
            out[current]["added" if line[0] == "+" else "removed"] += 1
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=argparse.FileType("r", encoding="utf-8"),
                        default=sys.stdin, help="UTF-8 file (default: stdin)")
    args = parser.parse_args()
    try:
        result = transform(args.file.read())
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    except (ValueError, TypeError, KeyError, OSError, OverflowError) as exc:
        parser.error(str(exc))
