#!/usr/bin/env python3
"""Compare literal citation keys in a LaTeX build with UTF-8 BibTeX files."""

import argparse
from collections import defaultdict
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET


AUX_COMMAND = re.compile(r"^\s*\\(citation|@input)\s*\{([^{}]*)\}")
BIB_HEADER = re.compile(
    r"^[ \t]*@([A-Za-z][\w-]*)\s*[{(]\s*([^\s,{}()]+)\s*,", re.MULTILINE
)
COMMENT_OPEN = re.compile(r"^[ \t]*@comment\s*([{(])", re.IGNORECASE | re.MULTILINE)


def clean_key(value, source):
    key = value.strip()
    if not key or re.search(r"[\s\\{}]", key):
        raise ValueError(f"Unsupported or empty key in {source}")
    return key


def read_aux(path):
    """TeX resolves chapter aux paths against the root output directory."""
    root = path.parent
    pending = [path]
    visited = set()
    while pending:
        current = pending.pop()
        if current in visited:
            continue
        visited.add(current)
        for number, line in enumerate(current.read_text(encoding="utf-8-sig").splitlines(), 1):
            match = AUX_COMMAND.match(line)
            if not match:
                if re.match(r"^\s*\\(?:citation|@input)\b", line):
                    raise ValueError(f"Unrecognized record in {current} line {number}")
                continue
            command, arg = match.groups()
            if command == "@input":
                child = (root / arg.strip()).resolve()
                if root not in child.parents or child.suffix.lower() != ".aux":
                    raise ValueError(f"Include is outside the build tree or not an aux file: {arg}")
                pending.append(child)
            else:
                for key in arg.split(","):
                    yield clean_key(key, current), f"{current.relative_to(root)} line {number}"


def read_bcf(path):
    root = ET.parse(path).getroot()
    if root.tag.rsplit("}", 1)[-1] != "controlfile":
        raise ValueError(f"Expected a Biber control file in {path}")
    for section in root.findall("./{*}section"):
        for entry in section.findall("./{*}citekey"):
            yield clean_key(entry.text or "", path), f"{path.name} section {section.get('number', '?')}"


def check_comments(text, path):
    """Avoid counting embedded entries whose treatment differs by backend."""
    for start in COMMENT_OPEN.finditer(text):
        opener = start.group(1)
        closer = "}" if opener == "{" else ")"
        depth = 1
        line = text.count("\n", 0, start.start()) + 1
        for i in range(start.end(), len(text)):
            if text[i] == opener:
                depth += 1
            elif text[i] == closer:
                depth -= 1
                if depth == 0:
                    break
            elif text[i] == "@":
                previous = text.rfind("\n", 0, i) + 1
                if BIB_HEADER.match(text, previous):
                    raise ValueError(f"Entry inside @comment in {path} line {line}. "
                                     "Check the active backend log and rendered bibliography.")
        else:
            raise ValueError(f"Unclosed @comment in {path} line {line}")


def declarations(paths):
    locations = defaultdict(list)
    for path in dict.fromkeys(p.resolve() for p in paths):
        if path.suffix.lower() != ".bib":
            raise ValueError(f"Expected a .bib file, got {path}")
        text = path.read_text(encoding="utf-8-sig")
        check_comments(text, path)
        for entry in BIB_HEADER.finditer(text):
            kind, key = entry.groups()
            if kind.lower() in {"comment", "string", "preamble"}:
                continue
            number = text.count("\n", 0, entry.start()) + 1
            locations[key].append(f"{path} line {number}")
    return locations


def audit(build, bibliographies):
    source = build.resolve()
    readers = {".aux": read_aux, ".bcf": read_bcf}
    read = readers.get(source.suffix.lower())
    if read is None:
        raise ValueError("Supply the root BibTeX .aux or Biber .bcf build record")
    requested = defaultdict(set)
    for key, location in read(source):
        requested[key].add(location)
    if requested.pop("*", None):
        print("Wildcard inclusion detected. Checking explicit keys only.")
    if not requested:
        raise ValueError("No explicit keys found. Check the selected build and bibliography backend.")

    declared = declarations(bibliographies)
    missing = sorted(requested.keys() - declared.keys())
    duplicate = sorted(key for key, refs in declared.items() if len(refs) > 1)
    for key in missing:
        print(f"Missing {key} | {', '.join(sorted(requested[key]))}")
    for key in duplicate:
        print(f"Duplicate {key} | {' | '.join(declared[key])}")
    print(f"Explicit keys {len(requested)} | Declared keys {len(declared)} | "
          f"Missing {len(missing)} | Duplicate {len(duplicate)}")
    print("Check the backend log for aliases, inheritance and separate bibliographies.")
    print("This audit checks literal keys only. Source identity and claim support remain unverified.")
    return 1 if missing or duplicate else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("build", type=Path, help="Root BibTeX .aux or Biber .bcf file")
    parser.add_argument("bibliographies", type=Path, nargs="+", help="One or more .bib files")
    args = parser.parse_args()
    try:
        return audit(args.build, args.bibliographies)
    except (OSError, ValueError, ET.ParseError) as exc:
        print(f"Audit incomplete | {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
