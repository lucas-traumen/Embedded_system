# Find the active RTOS configuration

## Work from the supplied project

When the project provides a skill index or scoped guides, select the one
covering the active kernel, port or device framework. Resolve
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
| Which target and options? | Board selection, kernel configuration, port and architecture | Effective flags, build warnings, linked symbols |
| What is deployed? | Image identifier or recorded programming step | Boot log, build fingerprint or supplied trace |

Treat a sample preset as a candidate. If a generated configuration or map
may be stale, check its target and inputs before relying on it. Explain which
observations concern the source tree, the build artifact or the running device.

## Identify what schedules each operation

1. Locate the selected kernel and version, the processor port and any API
   wrapper. Trace an application call through that wrapper. Check its units,
   error mapping and callback context against the installed implementation.
2. Follow startup through object creation, interrupt enable and scheduler
   start. Check whether early callbacks can run before queues, tasks or
   locks exist. Trace shutdown in the reverse direction.
3. Inspect effective settings for preemption, priority order, core affinity,
   time base and worker counts when relevant. Verify whether a feature was
   enabled in the final build and whether its dependencies were satisfied.
4. For a migration, describe which foreground responsibilities acquire an
   owner, what remains interrupt-driven and which initialization must stay
   independent of scheduling. Verify the port before choosing concrete APIs.

### Example

A default config declares two workers. The selected image creates one and
the trace shows callbacks serialized on that worker. Analyze waits using
one worker. Check the generated settings and startup code to explain the
difference before suggesting a configuration change.

## When the target is unclear

Ask for the smallest missing discriminator, such as the chosen build preset
or an image ID. Continue target-independent reasoning. A question about a
portable external device protocol rarely needs a host board selection.
