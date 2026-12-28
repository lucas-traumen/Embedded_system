# Fabrication and assembly handoff

## Identify the requested deliverable

Check the purchase or assembly specification, release notes and documented
output recipe. Record the selected design revision, variant, board thickness,
layer order, finish, relevant tolerances and accepted file conventions where
needed. For an archive review, keep the supplied archive intact. A release
candidate can be evaluated even when regeneration is outside scope.

## Generate and inspect a handoff

1. Establish whether the request covers bare boards, assembly or both.
   Confirm revision, variant, fabrication specification, origin, units and
   layer mapping. Inspect the project's jobsets, presets and output naming.
2. Generate into a clean staging directory from the verified revision.
   Follow the project's plotting and drill conventions. Check every required
   copper layer, outline, cutouts, masks, legends, plated and non-plated holes,
   slots and any requested drawings. Never patch generated artwork by hand.
3. For assembly, match the BOM, population flags, manufacturer part numbers,
   paste layers and placement file to the chosen variant. Reconcile references,
   quantities, side, units, origin, bottom-side convention and rotation against
   the assembler's format. Account for parts excluded from automated placement.
4. Reopen the generated layers and drill files together in a viewer. Check
   alignment, cutouts, holes, mask openings, paste, orientation, labels and
   critical clearances. Inspect the archive contents for missing, duplicate
   or stale files. Review actual outputs separately from the editor view.
5. Report the files produced, checks performed, unresolved constraints and
   any remaining release decision. Keep existing release artifacts intact
   unless replacement is in scope. Obtain explicit authorization before
   any external upload, order or submission.

## Reconcile the package by reference and revision

| Comparison | What can go wrong | How to check |
| --- | --- | --- |
| PCB vs fabrication plots | Wrong revision or missing inner layer | Compare outline features, copper layer order and the release recipe |
| Drills vs copper and outline | Different coordinate origins or units | Overlay at least two widely separated holes, plus a slot if present |
| BOM vs schematic variant | Incorrect quantities or fitted alternates | Expand grouped references and compare by reference, value and part number |
| Placement file vs assembly variant | Missing, duplicate or unwanted placements | Compare reference sets and explain deliberate omissions |
| Bottom side vs assembly convention | Rotation or mirroring error | Check an asymmetric polarized item against the assembler's drawing |

## Compare a folder and a release ZIP

Check the release instructions and working diff in the project that owns
the board. The staged folder and ZIP can have different revision histories
or one can be untracked. Confirm both belong to the intended release. A
parent project may reference a separate hardware revision. Include that
revision in the report when it affects which design was delivered.

For an exact comparison, use the bundled [compare_release.py](../scripts/compare_release.py)
with Python 3.8+ on a dedicated output folder and a ZIP outside it.
Resolve `SKILL_DIR` from this skill's `SKILL.md`, `PLOTS` from the
staged directory and `ZIP_FILE` from the candidate archive.

```sh
python3 "$SKILL_DIR/scripts/compare_release.py" "$PLOTS" "$ZIP_FILE"
```

If the ZIP wraps its files in a folder such as `plots/`, append
`--prefix plots`. The prefix maps expected paths. Extra files anywhere
in the archive remain visible. The helper reads regular files without
extracting the archive. It ignores directory entries and timestamps.

| Exit | Interpretation |
| --- | --- |
| 0 | The file names and bytes match the staged directory. Still verify revision, layer coverage and drill alignment. |
| 1 | Files are missing, extra or different. Inspect each difference, including embedded date or export metadata. |
| 2 | Comparison incomplete. Resolve the reported input, duplicate entry or archive problem before drawing a conclusion. |

If a mismatch is confirmed, preserve the supplied files. Rebuild a release
only when requested, then compare that candidate and inspect the actual
artwork. Two identical packages can both predate the current PCB.

### Worked decision

A placement file comes from an earlier revision and contains an unpopulated
part. Keep the discrepancy visible. Verify the variant and the intended
population policy. When authorized, regenerate the affected outputs together
from the same source. Check the resulting archive again before reporting
which discrepancies are resolved. A clean board DRC cannot establish the
contents of a previously generated archive.

Separate verified artifacts, missing inputs and remaining human decisions.
Include the actual output directory and verification results. Do not submit
files to a manufacturer without explicit authorization.
