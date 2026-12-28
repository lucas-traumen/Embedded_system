# Establish the KiCad project and revision

## Start from the task

When the project provides a skill index or scoped guides, select the one
covering the board variant, library or release process. Resolve
its supporting files from that guide. Check which instructions apply to
the current revision and distinguish them from archived examples. If a
private path is missing after cloning, look for the equivalent by role
in the checkout. Identify any unresolved local rule and continue with
independent checks.

For a new design, record its function, interfaces, supplies and load cases,
mechanical envelope, process limits and assembly variant. Identify which
requirements constrain the next action. Sketch functional groups, power
domains and connections before choosing footprints or routing. Mark unknown
dimensions as pending and keep unrelated design work moving.

For an existing design, read the relevant instructions, revision notes
and working changes in the project. Use the file or variant named by the
user to select a candidate. Look for these objects by their roles, even
when the folder name differs from the design name.

| Object | How to recognize it | What to confirm |
| --- | --- | --- |
| Project | `.kicad_pro` | Revision, rule settings, net classes and related files |
| Schematic root | `.kicad_sch` that instantiates the relevant sheet hierarchy | Child paths, repeated instances, selected variant and matching root |
| Board | `.kicad_pcb` | Title block, outline, reference set and relationship to the schematic |
| Dependencies | `.kicad_dru`, library tables, custom symbols, footprint directories, models and worksheets | Which are checked in, generated or configured per machine |
| Output recipe | Project jobsets, release instructions or documented plot settings | Source revision, layers and assembly options |

Ignore restore folders, automatic backups, history and exported artifacts
when choosing live design inputs unless the request names one. Multiple
variants may share one directory. Confirm the selected pair before comparing
connectivity. If a functional difference depends on the variant and the
evidence is ambiguous, ask which one is intended before editing.

## Inspect the local environment

Check the selected project and the actual KiCad version. Inspect available
capabilities before using an editor integration or automation service. Match
the active board path and revision to the request. The CLI reads saved files.
If the editor has unsaved work, label the evidence accordingly.

Prefer native editors, supported APIs or the project's established generator
for changes. Review the preview before applying schematic updates to a PCB.
Check additions, removals, footprint replacements, relinking and local field
overrides. Preserve UUIDs, sheet paths, groups, locks, placement and routing
outside scope. Avoid global text substitutions and incidental format upgrades.
After structured edits, reopen or parse with compatible KiCad tools, compare
the affected connectivity or geometry and inspect the resulting diff.

Compare one maintained sheet, library item and board region as relevant.
Match grid, field placement, references, naming, drawing style, net classes
and output conventions. Preserve local edits and intentional exceptions.
Never delete a lock file or assume a restored snapshot matches an open editor.

## Example of a relocated project

A checkout contains two boards, an older archive and one schematic root.
One board has the requested title and revision but a different filename.
Use its placed references and the selected schematic hierarchy to confirm
the pair. Treat the archive as release evidence only. A helper that pairs
files by basename cannot establish that the differently named files match.
Use the compatible editor or explicit independent checks and state any
unverified pairing.
