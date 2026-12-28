# Native checks and report interpretation

## Choose the evidence

A supplied report can be reviewed without installing KiCad. Identify the
source filename, version, revision, selected severity filters and which
checks were requested. A saved report cannot cover unsaved editor changes.

## Run checks on saved files

Run file-based reviews on a disposable copy. KiCad can write a project-local
`.kicad_prl` even with a separate report path. Keep the saved inputs, local
libraries and rules together. Do not copy a review snapshot back over the
working tree.

## Locate the helper from any checkout

Find this skill's loaded `SKILL.md`. Its parent contains `scripts/` and
`references/`. Use the bundled [check_design.py](../scripts/check_design.py).
Resolve the design separately from the project selected by the user.

For a POSIX shell, set `SKILL_FILE` to the resolved entry file and
`DESIGN_FILE` to the resolved input discovered above. Both must be full
paths discovered in this session. Assign both variables explicitly before
running the command. The working directory can be anywhere.

```sh
skill_dir=$(dirname "$SKILL_FILE")
python3 "$skill_dir/scripts/check_design.py" "$DESIGN_FILE"
```

On other platforms use the available Python 3.8+ interpreter and join
the entry file's parent with `scripts` and `check_design.py`. Pass the
design as a separate argument. Preserve spaces in paths. If the helper
is absent, report the missing bundled resource and use a compatible native
tool on a copy where possible.

| Selected input | Checks requested by the helper |
| --- | --- |
| `.kicad_pro` | ERC, DRC and parity using same-name schematic and board |
| Root `.kicad_sch` | ERC including its sheet hierarchy |
| `.kicad_pcb` | DRC without schematic parity |

Confirm the pair belongs together before using a project input. For unusual
layouts verify the actual pairing in the native editor. To refill zones in
memory, add `--refill-zones` to a command with a board.

- The helper copies the input folder to temporary storage and discards that
  copy after checking. Select a dedicated project folder. For relative paths
  that reach outside it, pass `--root` with the smallest project tree that
  contains those dependencies. The copy skips backups, history, locks and
  local preferences. For linked paths, stage a self-contained copy first.
  Check that library variables and absolute paths still resolve as intended.
- Supply `--cli` or `KICAD_CLI` for a trusted executable outside PATH.
  On Linux, pass `--appimage` followed by the actual path of a trusted
  installed package. The helper extracts it into temporary storage, runs its
  bundled CLI and removes the copy.
  Allow space for the unpacked application. Prefer a direct CLI for repeated
  checks. Never execute a launcher supplied inside an untrusted design.
- Reports go to a fresh temporary directory by default. Use `--out` for a
  new directory under an existing parent. Keep review reports outside the
  source tree. The helper requests all severities. `--refill-zones` refills
  in memory for the check. It never requests saving the board.
- Helper status `0` means no active findings reported by the requested
  checks. Status `5` means findings or KiCad's violation status, including
  possible warnings. Status `2` means incomplete execution. Read both the
  console and JSON. Verify the source and version before using a report.
- When a capability is missing, inspect `kicad-cli sch erc --help` or
  `kicad-cli pcb drc --help` for supported alternatives. Use a native
  report or the matching editor when possible. For static inspection,
  name the checks that remain unrun.

For version-specific behavior, consult the matching manual. The
[KiCad 10 CLI manual](https://docs.kicad.org/10.0/en/cli/cli.html)
documents the ERC, DRC, parity and zone options used here.

## Interpret results

Keep schematic violations by instance path, board violations, unconnected
items and schematic parity separate. An empty unconnected list does not
prove parity. Distinguish active errors, warnings, individually excluded
findings and rules disabled for the project. Review disabled or excluded
checks relevant to the request. Do not weaken rules to clear a report.

Compare like-for-like runs with the same files, library tables, configuration,
fonts, version and refill policy. A missing library, substituted font or
changed path variable can alter results without a circuit change. Identify
the objects and evidence behind differences. Report which checks could be
affected by an incomplete environment.

Use the JSON rule type and affected objects to separate follow-up work.
Keep all reported counts visible, including environment-dependent findings.

| Observation | Evidence to inspect |
| --- | --- |
| Many library lookup failures | Compare symbol and footprint tables, path variables, installed libraries and the project copy with the original environment. Report unresolved coverage. |
| Duplicate references and extra footprints | Group by item ID, position and footprint. A single item can appear in more than one finding. Check mechanical purpose, pad nets, board-only intent, schematic linkage and BOM or placement exclusions separately. |
| Several labels resolve to one power net | Follow both names through local and hierarchical connections. Check the intended rail domains before renaming or joining anything. |
| Legend clipped at the edge | Locate the marking and inspect the final silkscreen against the outline. Check font substitution and the fabricator's process limits. |

For example, four mounting features with the same placeholder reference
can appear as both duplicate references and extra board items. Verify
individual identities and any electrically connected pads. Excluding a
feature from a BOM alone does not explain its electrical intent. Leave
deletion, renumbering and rule exclusions out of a report-only review.

## Compare a change with a baseline

Match findings by rule, sheet instance, object identifiers or reference,
net and location. Track introduced, resolved and persistent findings
separately. Equal totals can hide a fixed short and a new clearance issue.
After a replacement, reconcile changed identifiers with the actual pads or
tracks before declaring an issue resolved.

On an authorized edit, repeat the original check under the same conditions.
If the inputs or enabled rules differ, identify the comparison as partial.
For a review with no baseline, report the current observations and avoid
attributing them to a particular change. If a board passes but the device
still fails, follow [08](08-board-firmware.md) across the physical boundary.

### Example of residual warnings

A report lists zero unconnected items and two parity warnings. Read the
objects and rule types under schematic parity. Compare their schematic
references and footprint identifiers with the actual board items. If a
library nickname differs, check the resolved definitions and pad mapping
before replacing anything. State that the selected checks found no open
connections while the two parity warnings still need review.
