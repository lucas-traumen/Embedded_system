# Select a PCB design reference

Identify the project revision, KiCad version, assembly variant and fabrication
process. Use project-approved copies first. The links below are starting
points. Match the manual to the installed major version and confirm commands
with the installed CLI help.

| Question | Source to check |
| --- | --- |
| Electrical function, dimensions or pinout | Manufacturer datasheet, package drawing, recommended land pattern and errata for the exact part |
| Schematic hierarchy, pin types or ERC | [Schematic Editor](https://docs.kicad.org/10.0/en/eeschema/eeschema.html) and the actual sheet instances and project exclusions |
| Footprint naming, drawing and library conventions | [KiCad Library Conventions](https://klc.kicad.org/) where adopted, local library policy and the actual component drawing |
| Board setup, routing, constraints or DRC | [PCB Editor](https://docs.kicad.org/10.0/en/pcbnew/pcbnew.html), selected project settings, custom rules and stackup |
| Automated reports and parity | [KiCad command-line interface](https://docs.kicad.org/10.0/en/cli/cli.html) and the installed command's supported flags |
| Fabrication output inspection | [Gerber Viewer](https://docs.kicad.org/10.0/en/gerbview/gerbview.html), the export recipe, plotted layers, drill files and the package received by manufacturing |

## Process limits and standards

Use the selected manufacturer's capabilities for the quoted service, layer
count, copper and finish. Confirm the assembler's stencil, orientation and
placement conventions separately. Record each relevant constraint with its
value, unit, process and source revision. State which limits are estimates.

When a project invokes an IPC document, use the
[IPC revision table](https://www.electronics.org/ipc-document-revision-table) to identify the edition, then open
the applicable document and clause for the agreed product requirements.
A catalog entry cannot establish numeric limits or compliance. If a
manufacturer limit and a project rule disagree, identify the conflict
before releasing a design. Keep library conventions, fabrication capability
and acceptance requirements separate.

## Workflow references

The project skills `incident-review-guide` and `process-doc` informed the
use of observable failures, explicit acceptance criteria and repeatable
handoffs in [06](06-verification.md), [07](07-fabrication.md) and
[08](08-board-firmware.md). These guides include the necessary steps.
No external skill installation or particular project layout is required.
