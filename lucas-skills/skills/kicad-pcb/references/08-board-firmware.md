# Check a board interface against its firmware

Use this for pin changes, bring-up failures, board variants or a review
that crosses schematic and firmware boundaries. A layout-only request
can finish without access to firmware.

## Follow a signal across the boundary

1. Pair the actual board revision and fitted variant with the firmware
   build under review. A schematic filename, family name or an old board
   configuration is only a lead. If the fitted part is unknown, distinguish
   design intent from what is present on the assembly.
2. Verify the pin using the exact order code, package drawing, orientation
   and function table. Start at the sheet instance and follow the placed
   symbol, physical pad, copper and connector to the receiving endpoint.
   Use [02](02-schematic.md) for the electrical path.
3. Compare the pin with the active board description, pin multiplexer,
   peripheral instance, pull setting, direction, polarity and interrupt
   configuration as applicable. Locate the selected build input and its
   generated output. Record any mismatch before recommending a board or
   firmware change.
4. Check the state before firmware starts, while configuration changes and
   during normal operation. Consider straps, reset, default pull networks,
   alternate populations, shared programming pins and bus ownership.
5. For a pin reassignment, list both endpoints, all affected variants,
   tests, fixtures and production outputs. Keep firmware changes, physical
   rework and powered tests within the user's authorization.

For several signals, use one row per endpoint. Include only useful columns.

| Board and variant | Sheet, reference, pin | Net, pad, destination | Firmware target and pin function | Reset and run state | Source and open check |
| --- | --- | --- | --- | --- | --- |
| Revision and population | Instance and package pin | Actual connectivity | Selected image and effective configuration | Direction, bias, polarity | Document locator or measured evidence |

## Diagnose a mismatch

A revision changes a peripheral enable signal from one controller pad to
another. The saved board matches its schematic. A previously released
image still configures the original pad. An electrical check can be clean
with this mismatch. Verify the actual image, both pin assignments and any
other use of the original pad before deciding which artifact to change.

For an observed failure, state where it was first seen. A log timestamp
can follow the physical event. If an authorized capture exists, correlate
it to a shared transition. An edge at the controller but none at the
receiver directs attention to the intervening circuit. An absent edge at
the controller also requires checking initialization and the stimulus.
Keep competing explanations visible until the evidence distinguishes them.

## Close the review

Report the first inconsistent mapping or the exact evidence still missing.
After authorized edits, repeat the affected mapping and [native checks](06-verification.md).
If a release is requested, check the staged files and delivered archive
with [07](07-fabrication.md). A board-only review leaves runtime behavior
unverified.
