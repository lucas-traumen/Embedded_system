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

## Follow a request across execution contexts

Map the public API to the kernel wrapper, bus owner, completion source,
dispatch context and waiting task. Note which operation copies data and
which stores a pointer. Verify the execution context even if the public
signature is unchanged.

| Boundary | What could break | Focused check |
| --- | --- | --- |
| Scheduler startup | Events become possible before their consumer exists | Earliest callback, object creation order and readiness |
| API wrapper | Unit conversion, zero timeout or accepted status changes meaning | Compare caller expectations with the active implementation |
| ISR to task | A new dispatch context changes legal operations and wake-up timing | Confirm port rules, payload publication and scheduling |
| Shared worker | A callback blocks the only executor capable of completing its wait | Trace wait dependencies under the configured worker count |
| Cancellation or teardown | A timed-out caller releases memory still reachable by a completion | Follow cancellation acknowledgement, outstanding references and final release |

### Example

A driver moves callbacks from a caller's thread to a shared service. The
callback submits a synchronous follow-up that only this service can run.
With one worker, the wait prevents that follow-up from executing until the
callback returns or times out. Check who performs the second operation and
whether another executor can progress. The unchanged function signature
hides a change in the execution contract. Verify worker progress, late
completion and shutdown under the new contract.

## Verify the change

For each affected caller, identify what it sees on acceptance, completion,
failure and retry. Check the actual diff against the expected files and
interfaces. Verify one previously working path and the changed path using
[07 Verification](07-verification.md). Distinguish a source change, a linked
image and behavior observed on a device.
