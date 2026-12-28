# Trace a change before editing

Use this guide for existing interfaces, callbacks, configuration or ownership
changes. Keep the analysis proportional to the requested change. For a review
or plan, stop at the findings and proposed checks.

## Establish the affected path

1. Identify the owning project, component, build variant and existing diff.
   Check project instructions for required analysis and review steps.
   Capture the current interface, behavior and first affected caller.
2. Where GitNexus is configured, check that its repository and revision
   match. Use `query` for the operation, `context` for the exact symbol
   and upstream `impact` for dependents. Check direct callers first. Report
   affected execution paths and any high-risk findings before editing.
   Use the project's change analysis such as `detect_changes` at its
   required checkpoint. Respect mandatory checks when tools are unavailable.
3. Validate the graph against source and build evidence. If no graph is
   configured, follow declarations, implementations, call sites, tests and
   linkage manually. Include function pointers, weak overrides, generated
   registration, conditional compilation and assembly entry points. An
   empty list of direct callers leaves indirect dispatch unresolved.
4. For generated projects, find the configuration input, generator, user
   extension points and build registration. Put changes in the maintained
   source. If regeneration is required, use the approved workflow or state
   the pending configuration and build step. Inspect regenerated differences
   for lost user edits, changed pins and unrelated settings.

## Follow a callback to the foreground

Trace the linked vector or polling entry, handler, acknowledgement, driver
dispatch and application consumer. Confirm which context owns each step.
Use the device documentation for flag semantics and ordering.

- **Registered callbacks.** Check instance or line selection, valid range,
  context lifetime and behavior before registration. Determine what happens
  if a pending event arrives during replacement or removal. Verify how
  dispatch becomes quiescent before freeing the old context.
- **Fixed hooks or weak symbols.** Keep the required signature, linkage and
  ownership. Verify the selected implementation in the link map. A wrapper
  or registered handler elsewhere in the tree may never be invoked.
- **Event handling.** Match the existing boundary between interrupt work
  and application processing. Verify worst-case latency before moving
  work. A debug trap for an unregistered event is a project decision.
  Establish the required release behavior for that condition.

### Example

An IRQ symbol has no C callers. The vector table names it, the handler
selects a callback by channel and the application registers its context
after startup. Moving interrupt enable earlier exposes a window with no
registered consumer. Check an event already pending at enable, independent
delivery on a second channel and removal during shutdown. A successful
build cannot establish the delivery order.

## Verify the change

For each affected caller, identify what it sees on acceptance, completion,
failure and retry. Check the actual diff against the expected files and
interfaces. Verify one previously working path and the changed path using
[07 Verification](07-verification.md). Distinguish a source change, a linked
image and behavior observed on a device.
