# Design and review a schematic

## Find the circuit actually in use

Start at the root sheet. Follow sheet instances and ports to the selected
reference. A repeated sheet can have several instances. Record the sheet
path, unit and reference before changing a shared definition. A filename
or library nickname can describe a different part from the fitted one.

Check the placed symbol, value, manufacturer part number, package, footprint
and variant against the BOM and assembly intent. Resolve conflicts before
using a pinout. Distinguish a verified alternate from a part with a similar
name. If the manufacturer splits information between a datasheet, package
drawing, errata and layout guide, open the applicable documents.

## Design and read a sheet

- Follow a neighboring sheet for grid, text, field placement, title blocks,
  signal flow and hierarchy. Keep related parts together. Make connector
  functions, rail voltages, signal direction and active polarity legible.
- Verify actual connected endpoints. Inspect wire ends, junctions, label
  scope, bus entries, hierarchical ports and hidden power pins. Check the
  resulting netlist or cross-probe critical paths. A visually touching line
  can still be disconnected.
- Trace rails from source to load and back. Check ratings, load cases,
  startup, enables, pull networks, bypass components, protection and test
  access against the actual circuit requirements. Account for powered and
  unpowered interfaces and optional population.
- Confirm the physical driver before adding a power flag. Check each unused
  pin's required state before applying a no-connect marker. Fix an incorrect
  pin type at its owning definition when that change is in scope.
- Render or inspect the sheet at a readable scale after edits. Look for
  overlapping labels, ambiguous crossings, detached wires and hidden values.

## Trace a component through the design

For a new part or replacement, verify every pin. For a focused review, trace
the affected paths, including power, grounds, exposed pads and shared pins.
Keep a compact mapping when ambiguity matters.

| Manufacturer pin and function | Symbol unit, pin number and type | Schematic net | Footprint pad number and board net |
| --- | --- | --- | --- |
| Read from the selected package drawing | Check the actual placed symbol | Resolve the sheet instance | Inspect the placed footprint and connected copper |

Check pin numbering independently of graphic order. Inspect stacked or
repeated pads, thermal connections, separate power units, mounting tabs,
NC and reserved pins. Verify the viewing direction of pin 1, the connector
mating face and bottom-side mirroring. Where an interface crosses boards,
compare both connector pinouts in the same physical orientation.

## Check behavior across sheets

Choose one signal or supply and trace it to a real endpoint. Record the
source component and pin, intervening parts, labels or sheet ports and the
destination component and pin. Check direction, rail compatibility, reset
state and intended behavior with either side unpowered. Obtain thresholds
and limits from the actual device documents. Verify the result with a
netlist, cross-probe or editor connectivity view.

### Worked example

A controller connects to two instances of the same channel sheet. Both
instances display an identically named signal. Inspect the label scope and
each instance path. Compare the resolved nets at both component pins. If
the channels should be independent but resolve to one net, locate the first
shared connection before proposing a label or port change. Verify the other
channel and any intentional shared nets after an authorized edit.

## Close the review

For a controller pin change or an interface shared with software, trace
the selected variant and effective pin function using [08](08-board-firmware.md).

For each supported issue, identify the instance, reference, pin and net.
Give the operating condition, expected behavior, observed discrepancy and
one way to verify a correction. Separate missing evidence from proven
connectivity defects. For a sheet change, check the rendered result and
rerun ERC on the root containing all affected instances.
