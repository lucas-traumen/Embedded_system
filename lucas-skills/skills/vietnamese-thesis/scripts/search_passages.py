#!/usr/bin/env python3
"""Rank passages from explicit local files in memory. Emit JSON for source review."""

import argparse
from bisect import bisect_left
from collections import Counter
import json
from math import log1p
from pathlib import Path
import re
import shutil
import subprocess
import unicodedata


WORD = re.compile(r"[^\W_]+")
MARKER = re.compile(r"<!--\s*(?:source_)?page:?\s*(\d+)\s*-->", re.I)
WINDOW, OVERLAP = 140, 28


def sections(path, warnings):
    """Yield one PDF page or one text region between source page markers."""
    if not path.is_file():
        raise ValueError("expected an existing regular file")
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        tool = shutil.which("pdftotext")
        if not tool:
            raise ValueError("pdftotext is unavailable")
        result = subprocess.run(
            [tool, "-layout", "-enc", "UTF-8", str(path.resolve()), "-"],
            capture_output=True, check=True, timeout=90,
        )
        if result.stderr.strip():
            warnings.append(f"{path}: pdftotext reported extraction warnings")
        pages = result.stdout.decode("utf-8").removesuffix("\f").split("\f")
        for page, body in enumerate(pages, 1):
            if body.strip():
                yield {"pdf_page": page}, None, body
            else:
                warnings.append(f"{path}: no extractable text on PDF page {page}")
        return

    if suffix not in {".md", ".markdown", ".txt"}:
        raise ValueError("expected Markdown, text or PDF")
    locator, start, lines = {}, 1, []
    with path.open(encoding="utf-8-sig") as stream:
        for number, line in enumerate(stream, 1):
            match = MARKER.fullmatch(line.strip()) if suffix != ".txt" else None
            if match:
                yield locator, start, "".join(lines)
                locator, start, lines = {"source_page_hint": int(match[1])}, number + 1, []
            else:
                lines.append(line)
    yield locator, start, "".join(lines)


def passages(path, query, warnings):
    for locator, first_line, body in sections(path, warnings):
        body = unicodedata.normalize("NFC", body)
        words = list(WORD.finditer(body))
        breaks = [m.start() for m in re.finditer("\n", body)] if first_line else []
        for i in range(0, len(words), WINDOW - OVERLAP):
            group = words[i:i + WINDOW]
            counts = Counter(m[0].casefold() for m in group)
            found = {term: counts[term] for term in query if term in counts}
            hit = {"source": str(path), **locator}
            if found:
                # Keep boundary signs and units such as a leading minus or trailing %.
                left = words[i - 1].end() if i else 0
                right = words[i + WINDOW].start() if i + WINDOW < len(words) else len(body)
                if first_line:
                    hit["lines"] = [
                        first_line + bisect_left(breaks, pos)
                        for pos in (group[0].start(), group[-1].end())
                    ]
                hit["passage"] = body[left:right].strip()
            yield hit, found, len(group)
            if i + WINDOW >= len(words):
                break


def search(paths, query, limit):
    """Compute BM25 statistics across all windows, retaining only matches."""
    warnings, matched, seen = [], [], set()
    frequency = Counter()
    windows = tokens = 0
    for path in paths:
        try:
            resolved = path.resolve()
            if resolved in seen:
                continue
            seen.add(resolved)
            before = windows
            for hit, counts, length in passages(path, query, warnings):
                windows += 1
                tokens += length
                if counts:
                    matched.append((hit, counts, length))
                    frequency.update(counts.keys())
            if windows == before:
                warnings.append(f"{path}: no searchable words")
        except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
            warnings.append(f"{path}: {exc}")

    average = tokens / windows if windows else 1
    weights = {term: log1p((windows - n + 0.5) / (n + 0.5))
               for term, n in frequency.items()}
    for hit, counts, length in matched:
        norm = 1.2 * (0.25 + 0.75 * length / average)
        hit["score"] = round(sum(weights[t] * n * 2.2 / (n + norm)
                                 for t, n in counts.items()), 6)
    ranked = sorted((h for h, _, _ in matched), key=lambda h: -h["score"])
    return {"mode": "BM25", "windows": windows, "warnings": warnings,
            "hits": ranked[:limit]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--top-k", type=int, default=6, help="Maximum passages to return")
    parser.add_argument("query", help="Keywords in the language of the sources")
    parser.add_argument("files", type=Path, nargs="+", help="Local PDF, Markdown or text files")
    args = parser.parse_args()
    query = sorted(set(WORD.findall(unicodedata.normalize("NFC", args.query).casefold())))
    if not query or args.top_k < 1:
        parser.error("provide searchable keywords and a positive --top-k")
    output = search(args.files, query, args.top_k)
    print(json.dumps(output, indent=2, ensure_ascii=False))
    return 0 if output["windows"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
