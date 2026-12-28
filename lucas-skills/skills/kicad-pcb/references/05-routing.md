# Routing, planes and electrical constraints

## Route and inspect the return path

Trace each critical connection from source pin to receiver pin, including
series elements, connectors, vias and the return conductor on every layer.
Select the checks justified by the circuit.

| Path | What to verify |
| --- | --- |
| Supply and load | Continuous and transient current, voltage drop, temperature assumptions, neck-downs, via transitions, current sharing and thermal paths |
| Sensitive analog | Reference stability, shared return impedance, coupling, leakage paths, protection placement and noise sources |
| Switching power | High current slew loops, switch-node extent, feedback return, sense routing and thermal dissipation |
| Fast or differential | Edge rate, reference planes, layer transitions, return paths across gaps, termination, stubs, skew and coupling constraints |
| External interface | Connector orientation, protection and return path at entry, mechanical strain and chassis bonding intent |

For impedance, use an applicable stackup and verified geometry or a
fabricator-approved result. Derive length or skew limits from the interface
budget and actual endpoints. State propagation assumptions. For thermal,
current or insulation claims, state the applicable conditions, source and
margin. Withhold unsupported dimensions and compliance claims.

## Verify the affected area

Inspect ratsnest connections, intended connectivity and actual copper.
Refill affected zones for analysis and check priorities, net membership,
islands, narrow bridges, thermal reliefs and return continuity. A zone outline
alone cannot establish copper connectivity. Inspect both faces, inner
reference layers and relevant mechanical views.

For a placement or route change, compare coordinates, orientation, affected
nets, vias, rule findings and the surrounding copper before and after. Report
the affected reference, pad, layer and coordinates with units and origin.
If the available tool can only inspect or export, give a precise edit plan
and state which geometry remains unmodified.

## Diagnose a route by its physical path

1. Mark the source and load pins, series components, branches and relevant
   reference conductors. Identify each layer transition and where the return
   current can cross between references.
2. Compare the geometry along the actual connection with the constraints
   and their source. Include narrow sections at pads, via entries, neck-downs
   through dense regions and portions on a different layer.
3. Check filled copper on each reference layer. Look for a slot, a cutout,
   a boundary between nets or an island that interrupts the intended path.
   Establish whether an apparent bridge is connected copper.
4. Propose the smallest change that addresses the identified constraint.
   State which affected sections need a new geometry calculation, which
   rules can be checked in the editor and which claims require measurement.

### Worked example

A differential pair changes layers next to a plane slot. Trace each member
and its reference through the transition. If the reference is interrupted,
evaluate a route over continuous copper or a different transition point.
Check which conductors actually share a net before proposing a return via.
Avoid inventing a width and gap from the impedance target alone.

To verify the alternative, compare the stackup, pair geometry, via transition,
stubs and skew against the interface requirements. Refill zones, rerun DRC
and inspect the resulting copper. Distinguish calculated impedance from
measured performance on a fabricated board.
