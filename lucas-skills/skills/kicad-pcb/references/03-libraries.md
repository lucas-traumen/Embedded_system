# Symbols, footprints and 3D models

## Resolve an item after cloning

Start with a reference designator and the identifier on the actual placed
item. Split the library nickname from the item name. Do not infer either
from the machine's folder names.

1. Compare the KiCad version and configuration profile on each machine.
   Resolve the nickname and item through project and global `sym-lib-table`
   and `fp-lib-table`, including referenced tables and path variables.
   Check case, missing paths and file access. Inspect
   project-relative, variable-based and absolute model paths separately.
2. Compare the placed symbol or footprint with its current library definition.
   A working placed copy may outlive its source library. Distinguish a stale
   copy, an intentional override and a missing library before changing either.
3. For a new library item, inspect a maintained peer for naming, fields,
   graphics and models. Keep changes local to the requested scope. Check
   other consumers before changing a shared definition. Avoid bulk refreshes
   and global path changes during a single-board task.
4. Derive pad geometry from the recommended land pattern and the actual
   fabrication and assembly process. Verify pitch, rows, dimensions, finished
   holes, plating, slots, mask, paste, courtyard, fabrication outline,
   silkscreen, polarity, origin and rotation. Show conversions and distinguish
   recommended dimensions from calculated or process-specific choices.
5. Check the actual model, units, origin, rotation, seating plane, height and
   mating envelope. A plausible 3D rendering cannot verify pad numbering.
   Confirm geometry with dimensions and the mechanical drawing.

Use [KiCad Library Conventions](https://klc.kicad.org/) where the project
adopts them or lacks a convention. Apply the rules for the actual part type.

## Isolate a missing dependency

| Symptom | Inspect first | Confirm before acting |
| --- | --- | --- |
| Unknown nickname | Active table entries and referenced tables | Which table, variable or library is absent on this machine |
| Nickname resolves, item absent | Target library content and exact item name | Spelling, case, library revision and any rename |
| Placed geometry differs from source | Pads, drill shapes, layers, text and local fields | Whether a project override was intentional |
| Footprint renders, model missing | Model path, variable expansion and actual file | Path resolution independently of pad geometry |
| Model looks mirrored or misplaced | Package orientation and model transform | Physical origin, board side, seating plane and pin 1 |

If a path only exists on another workstation, find the actual resource
in the current checkout or an approved library installation. Compare its
identity and revision before proposing a portable project-relative mapping.
If the file is absent, report the missing nickname, item, model or variable
and how to obtain it through the project's documented process. Keep global
settings unchanged during diagnosis.

## Validate a new or changed item

Use the manufacturer's exact package drawing and land pattern. State the
drawing view and pin 1 orientation before mapping pins to pads. Compare
every numbered connection, including repeated pads and exposed metal.
Verify mechanical or non-electrical features separately. Preview the item
in a disposable design before updating an existing placement.

A connector can appear correct in 3D even when the drawing shows its mating
face and the footprint is viewed from the board side. Align both views to
the same physical datum and trace two asymmetric pin positions plus the
orientation mark. Verify all remaining pins and check the mating part.
