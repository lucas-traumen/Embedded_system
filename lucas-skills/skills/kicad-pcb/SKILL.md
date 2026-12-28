---
name: kicad-pcb
description: >-
  Design, edit, debug or review KiCad PCBs and their schematics, symbols,
  footprints and 3D links. Use for placement, routing, stackup, ERC, DRC,
  schematic-to-board consistency, Gerbers, drills and assembly handoff.
  Applies to KiCad design files and reports, including projects with custom libraries.
---

# KiCad PCB design

Reply in the user's language. Keep reviews and plans read-only. Run native
checks on a disposable copy. Preserve locks, unrelated edits and unsaved
work. Exporting files does not authorize submission or ordering.

For pins, pads, values and device-specific constraints, open the manufacturer's
documents for the exact part and package in this task. Verify pin 1 and
viewing direction. Follow project source rules. Cite revision and section or page.
Use the selected fabricator's limits. Defer decisions that lack evidence.

## What to read

Resolve links relative to the file containing them. Find project inputs
in the user's workspace. Combine only the guides needed.

- For a new board, clone or edit, read [01 Project](references/01-project.md) to select the active design.
- Circuit or pinout → [02 Schematic](references/02-schematic.md) for sheet instances, power and nets.
- Symbol, footprint or 3D model → [03 Libraries](references/03-libraries.md) for paths, pads and geometry.
- Stackup, outline or component move → [04 Placement](references/04-placement.md) for constraints and fit.
- Tracks, planes or impedance → [05 Routing](references/05-routing.md) for signal and return paths.
- ERC, DRC or parity → [06 Checks](references/06-verification.md) for reports and the bundled [helper](scripts/check_design.py).
- Gerbers, drills, BOM, assembly or ZIP → [07 Fabrication](references/07-fabrication.md) for release checks.
- Pin reassignment, board variants or bring-up → [08 Board and firmware](references/08-board-firmware.md).
- Manuals, library conventions or fabrication standards → [09 Sources](references/09-sources.md).

For a footprint replacement, select the board with 01, map pins with
02–03, then check fit and connectivity with 04 and 06. For a DRC report
alone, start with 06. Report affected objects, evidence and open questions.
