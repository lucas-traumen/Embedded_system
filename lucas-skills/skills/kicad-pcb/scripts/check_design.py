#!/usr/bin/env python3
"""Run native KiCad checks on a temporary project copy and keep fresh JSON reports."""

import argparse
from collections import Counter
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tempfile


def within(path, folder):
    return path == folder or folder in path.parents


def snapshot(root, destination):
    # KiCad can create or update a .kicad_prl even when the board is never saved.
    ignore = shutil.ignore_patterns(".git", ".svn", ".history", "*-backups",
                                    "_restore_backup_*", "_layout_backup_*",
                                    "*.lck", "*.kicad_prl", "fp-info-cache")

    def skip(directory, names):
        omitted = ignore(directory, names)
        for name in set(names) - omitted:
            entry = Path(directory) / name
            if entry.is_symlink():
                raise ValueError(f"Linked path {entry}. Stage a self-contained copy first.")
        return omitted

    shutil.copytree(root, destination, ignore=skip)


def jobs_for(source, refill):
    if source.suffix == ".kicad_pro":
        paths = [source.with_suffix(suffix) for suffix in (".kicad_sch", ".kicad_pcb")]
    elif source.suffix in {".kicad_sch", ".kicad_pcb"}:
        paths = [source]
    else:
        raise ValueError("Expected a .kicad_pro, root .kicad_sch or .kicad_pcb file")
    for path in [source, *paths]:
        if not path.is_file():
            raise ValueError(f"Missing {path}. Use the exact schematic or board for a single check.")
    if refill and source.suffix == ".kicad_sch":
        raise ValueError("Zone refill requires a board")
    for path in paths:
        if path.suffix == ".kicad_sch":
            yield path, "sch", "erc", []
        else:
            flags = ["--schematic-parity"] if len(paths) == 2 else []
            if refill:
                flags.append("--refill-zones")
            yield path, "pcb", "drc", flags


def items(obj, field):
    values = obj[field]
    if not isinstance(values, list) or any(not isinstance(v, dict) for v in values):
        raise ValueError(f"Invalid report field {field}")
    return values


def summarize(path, source, parity):
    report = json.loads(path.read_text(encoding="utf-8"))
    if Path(report["source"]).name != source.name:
        raise ValueError(f"Unexpected report source in {path}")
    print(f"KiCad {report['kicad_version']} | {source.name} | {path}")
    if source.suffix == ".kicad_sch":
        sheets = items(report, "sheets")
        if not sheets:
            raise ValueError("ERC report has no sheets")
        groups = [(f"sheet {s['path']}", items(s, "violations")) for s in sheets]
    else:
        groups = [(key, items(report, key)) for key in ("violations", "unconnected_items")]
        if parity:
            groups.append(("schematic_parity", items(report, "schematic_parity")))
        else:
            print("  Schematic parity not requested")
    active = 0
    for name, group in groups:
        counts = Counter()
        for entry in group:
            level = entry["severity"]
            if entry.get("excluded") or level == "exclusion":
                counts["excluded"] += 1
            elif level in {"error", "warning"}:
                counts[level] += 1
                active += 1
            else:
                raise ValueError(f"Unknown issue severity {level!r}")
        print(f"  {name}  errors={counts['error']}  warnings={counts['warning']}"
              f"  excluded={counts['excluded']}")
    if "ignored_checks" in report:
        ignored = [row["key"] for row in items(report, "ignored_checks")]
        print("  Ignored checks  " + (", ".join(ignored) or "none"))
    else:
        print("  Ignored checks unavailable in this report")
    return active


def find_cli(args, workspace):
    if args.appimage:
        package = args.appimage.expanduser().resolve(strict=True)
        if not package.is_file() or package.suffix.lower() != ".appimage":
            raise ValueError("Supply a trusted installed KiCad AppImage")
        print(f"Extracting {package} temporarily", flush=True)
        subprocess.run([str(package), "--appimage-extract"], cwd=workspace,
                       stdout=subprocess.DEVNULL, check=True)
        for root in ("squashfs-root", "AppDir"):
            for folder in ("usr/bin", "bin"):
                exe = workspace / root / folder / "kicad-cli"
                if exe.is_file() and os.access(exe, os.X_OK):
                    return str(exe)
        raise ValueError("Cannot locate bundled kicad-cli. Supply --cli with its path.")
    cli = shutil.which(os.path.expanduser(args.cli))
    if not cli:
        raise ValueError("kicad-cli not found. Supply --cli or --appimage.")
    if cli.lower().endswith(".appimage"):
        raise ValueError("Supply a trusted KiCad AppImage using --appimage.")
    return os.path.abspath(cli)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Project with matching roots, schematic or board")
    tools = parser.add_mutually_exclusive_group()
    tools.add_argument("--cli", default=os.environ.get("KICAD_CLI", "kicad-cli"),
                       help="Path to the KiCad CLI executable")
    tools.add_argument("--appimage", type=Path, help="Trusted installed KiCad AppImage to extract temporarily")
    parser.add_argument("--root", type=Path, help="Project tree to copy (default: input folder)")
    parser.add_argument("--out", type=Path, help="New report folder outside the project")
    parser.add_argument("--refill-zones", action="store_true", help="Refill in memory for DRC")
    args = parser.parse_args()
    selected = args.input.expanduser()
    source = selected.parent.resolve() / selected.name
    root = args.root.expanduser().resolve() if args.root else source.parent
    if not within(source, root) or not root.is_dir():
        raise ValueError("The project root must contain the selected input")
    if root == Path.home().resolve() or within(Path(tempfile.gettempdir()).resolve(), root):
        raise ValueError("Use a dedicated project directory outside the temporary directory root")
    jobs = list(jobs_for(source, args.refill_zones))
    out = args.out.expanduser().resolve() if args.out else None
    if out and within(out, root):
        raise ValueError("Choose a new report folder outside the project")
    if out and out.exists():
        raise ValueError(f"Report directory already exists: {out}")
    with tempfile.TemporaryDirectory(prefix="kicad-snapshot-") as tmp:
        cli = find_cli(args, Path(tmp))
        common = ["--format", "json", "--severity-all", "--exit-code-violations"]
        for _, group, check, flags in jobs:
            help_text = subprocess.check_output([cli, group, check, "--help"], cwd=tmp,
                                                stderr=subprocess.STDOUT, text=True)
            for flag in [*common, "--output", *flags]:
                if flag.startswith("--") and flag not in help_text:
                    raise ValueError(f"{check} lacks {flag}. Check the installed CLI's native options.")
        project = Path(tmp) / "project"
        print(f"Saved input  {source}\nSnapshot root  {root}")
        snapshot(root, project)
        if out:
            out.mkdir(mode=0o700)
        else:
            out = Path(tempfile.mkdtemp(prefix="kicad-checks-"))
        found = False
        for original, group, check, flags in jobs:
            staged = project / original.relative_to(root)
            report = out / (check + ".json")
            cmd = [cli, group, check, *common, *flags, "--output", str(report), str(staged)]
            print(shlex.join(cmd), flush=True)
            result = subprocess.run(cmd, cwd=staged.parent, check=False)
            if result.returncode not in (0, 5):
                raise ValueError(f"{check} failed with code {result.returncode}. Checks incomplete.")
            active = summarize(report, original, "--schematic-parity" in flags)
            found |= bool(active or result.returncode == 5)
    return 5 if found else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, TypeError, KeyError, subprocess.SubprocessError) as exc:
        print(f"Checks incomplete: {exc}", file=sys.stderr)
        sys.exit(2)
