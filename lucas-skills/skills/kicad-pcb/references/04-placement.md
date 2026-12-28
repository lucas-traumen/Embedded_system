# Board setup and placement

## Establish constraints before placing parts

- Read Board Setup, layer stack, design rules, net class assignments,
  project settings and any `.kicad_dru` file. Inspect the effective constraint
  at the affected object. Check rule scope, order, overrides, keepouts,
  disabled checks and exclusions. Distinguish target routing preferences
  from minimum allowed dimensions.
- Identify the intended fabrication process, copper thickness, dielectric
  stackup, drill and via options, tolerances and assembly limits. Record
  which dimensions are fixed, calculated or provisional. Do not import
  widths, spacing, via sizes or layer counts from an unrelated board.
- Resolve the outline, cutouts, mounting pattern, dimensions, connector
  datums, mating direction, enclosure and height limits. Preserve the
  project origin, locked items, mounting features and reserved areas.
  Verify closed contours on `Edge.Cuts` and watch for duplicate edges,
  gaps and unsupported slots.

## Place by function and physical path

1. Start with mechanically constrained features. Verify edge overhang,
   insertion and cable clearance, fastener heads, tools, access for probes
   and assembly on both sides.
2. Identify the actual current loops and critical interfaces. Place each
   functional group around its constraints. Follow the exact component
   layout guide for bypass paths, converter loops, sense points, exposed
   pads, oscillator networks and antenna keepouts where applicable.
3. Inspect the whole path between power and return pins, including planes
   and vias. Check where switching currents or heat could affect sensitive
   nodes. Explain a proposed move using the affected path or dimension.
4. Keep orientations, reference text, polarity marks and grouping consistent
   with the project's existing layout. Check text after mirroring and inspect
   courtyard, package body and connector access independently.

## Evaluate a move before applying it

Capture the original position, board side, rotation, locked state and
coordinates of fixed interfaces. Use a common origin and units. Identify
the specific constraint driving the change and the other constraints that
must still hold.

| If the goal is to | Compare before and after |
| --- | --- |
| Move a connector to an edge | Mating datum, outline clearance, shell overhang and access to the latch |
| Shorten a bypass path | Pin-to-pad route, return connection, vias and loop area |
| Move a heat source | Copper connection, airflow assumptions and proximity to temperature-sensitive parts |
| Ease assembly | Courtyard, component height, tooling clearance, polarity and test access |

### Worked example

Two positions satisfy the connector courtyard. One obstructs the mating
plug after the enclosure is installed. Align the board and enclosure to the
same mounting datum, overlay the plug envelope and inspect its insertion
path. If the mating drawing is unavailable, report the verified board
clearance and identify the dimension still needed. Withhold an unsupported
mechanical fit claim.

## Verify placement

After a move, inspect both sides, nearby components, connected tracks and
planes. Recheck open connections, clearances, affected rules, text orientation
and test access. Confirm that unrelated placements and locked geometry
remain unchanged. For a review, describe the proposed move and its evidence
without applying it.
