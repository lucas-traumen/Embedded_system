# Read the evidence for the exact part

Identify the component being driven. For an external device, separate its
part number from the host controller and board. Confirm the mode, interface,
package and silicon revision only where they affect the operation.

Follow the project's document policy. Open the manufacturer's datasheet in
this task, using approved copies or the manufacturer's site where permitted.
Match the full part number to the variants covered. A document revision
letter can differ from the device suffix. Read applicable table rows,
footnotes and diagrams. Check errata for the selected silicon.

Use the additional sources that govern the operation.

| Decision | Evidence |
| --- | --- |
| External component | Protocol, commands, electrical limits and applicable errata |
| On-chip peripheral | Chip datasheet, peripheral reference manual, clock tree and silicon errata |
| Host | Active driver framework, bus implementation, kernel port and effective configuration |
| Board | Schematic and board configuration for wiring, power, pin routing, resets and external clocks |

Without a matching datasheet, withhold driver code. If a matching datasheet
delegates details to a programming guide or reference manual, open that
source too. When sources disagree, check the variant, document scope and
errata, then cite the discrepancy. Leave unresolved operations unwritten.
Continue verified work without guessing constants or returning false success.

## Find the document from a fresh checkout

1. Start with the actual order code in the project's BOM, schematic,
   configuration, approved parts list or user request. Compare it with the
   supported parts table. Resolve conflicts between the assembly variant
   and the configured driver before relying on package-dependent details.
2. Follow the project's document index or supplied attachments. If a local
   link no longer resolves, search permitted sources by manufacturer, part
   number and document ID. When allowed, use the manufacturer's product
   page to retrieve the original document. Open the document itself.
3. Read the register or command section together with its access notes,
   mode restrictions, timing diagram and ordering requirements. Check
   column headings and footnotes on the original page when extracted text
   loses layout. Match the errata to the actual revision.
4. If the source is inaccessible, identify exactly which document, variant
   or section is missing. Request that item after checking permitted sources.
   Style review, tracing existing code and planning tests can still proceed.

## Record what supports the change

Trace the caller to the bus or register. For each changed operation, connect
the requirement to the code and an independent check. Capture the document
ID, revision and section, table or page before coding. For an unversioned
manual, give the exact URL and section and flag the missing revision. Keep
the evidence in the response or existing project notes.

| Question | Record |
| --- | --- |
| What is specified? | Relevant variant, mode, conditions and locator for the exact requirement |
| What is derived? | Formula, units, limiting case, rounding and margin |
| What is chosen locally? | Retry budget, scheduling policy, application limits and failure behavior |
| How will it be verified? | Expected transaction, state change, measurement or failure result |

### Example of conflicting evidence

A header defines a field for a whole family. The selected package table
marks the field reserved. Check the manual and errata that apply to that
variant. Keep the affected write out of the patch until the permitted access
is established. Quote the conflicting locators and explain which independent
operations remain verified. Never assign a guessed reset value to make a
test pass.
