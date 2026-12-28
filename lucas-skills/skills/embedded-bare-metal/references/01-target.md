# Find the active firmware image

## Work from the supplied project

When the project provides a skill index or scoped guides, select the one
covering the peripheral, startup sequence or generator. Resolve
its supporting files from that guide. Check which instructions apply to
the current revision and distinguish them from archived examples. If a
private path is missing after cloning, look for the equivalent by role
in the checkout. Identify any unresolved local rule and continue with
independent checks.

Start at the file, build command or target named by the user. Locate the
owning build manifest and read the instructions that govern that directory.
If there is a repository, inspect changes for that target and keep local
edits intact. For a standalone snippet, work with the evidence supplied.

Follow the source into its actual build. Directory names vary. Use these
relationships to locate evidence in any checkout.

| Question | Inspect | Check against |
| --- | --- | --- |
| Which sources contribute? | Build preset, target source list, generated make rules | Compiler invocation, object list or link map |
| Which header wins? | Include order, generated headers, conditional definitions | Resolved include or preprocessed translation unit |
| Which target and options? | Board selection, startup file, linker script | Effective flags, build warnings, linked symbols |
| What is deployed? | Image identifier or recorded programming step | Boot log, build fingerprint or supplied trace |

Treat a sample preset as a candidate. If a generated configuration or map
may be stale, check its target and inputs before relying on it. Explain which
observations concern the source tree, the build artifact or the running device.

## Locate the foreground

1. Follow the reset path through clock setup, board initialization, interrupt
   enable and entry into the main loop. For a bootloader and application,
   select the image that owns the event under review.
2. Find the loop, polling function or cooperative dispatcher that advances
   the operation. Identify which callbacks run inline, inside an interrupt
   or later in the foreground. Check the actual vector binding and any weak
   definitions overridden by the application.
3. Verify the clock and pin configuration used by the selected peripheral.
   Identify the owner of each resource, including configuration generated
   outside the driver's directory. Keep user code in the supported regions.
4. If the project includes an unused kernel, follow the code linked into
   this image. Keep the solution compatible with the observed dispatcher.

### Example

A sample project enables interrupt-driven reception. The current target
compiles a polling adapter and the linked handler is a default stub. Check
the poll interval and the status-read path first. Confirm the deployed
image before attributing a missing interrupt to the controller.

## When the target is unclear

Ask for the smallest missing discriminator, such as the chosen build preset
or an image ID. Continue target-independent reasoning. A question about a
portable external device protocol rarely needs a host board selection.
