# Verify bare-metal firmware and report evidence

## Choose checks for the requested work

- **Review** — Inspect the requested scope without editing files or operating
  hardware. Establish the triggering path and observable impact. Separate a
  new regression from pre-existing behavior. If no defect is established,
  identify the untested branch or missing evidence.
- **Diagnosis** — Reconstruct the failure in time order. Locate the first
  discrepancy between expected and observed behavior. Give the next
  measurement and explain how each likely result changes the diagnosis.
- **Design** — Specify the caller, ownership transitions, timing requirements,
  error contract and acceptance checks. Keep proposals separate from observed behavior.
- **Implementation** — Check the diff and run the smallest relevant tests
  available, followed by the selected build where possible. Respect project
  approvals. Require explicit scope for flashing, reset, erasure or board I/O.

## Isolate a regression

1. Pin the failing image, configuration and stimulus. Record the last
   known passing case and the first observed failure. Keep separate
   timestamps for the source event and detection. Align clocks with a
   shared marker before inferring delays across devices.
2. Reproduce the exact symptom at an observable boundary if possible.
   A clean process exit alone can miss a stale output. For intermittent
   failures, compare occurrences per attempt under the same load and
   account for tracing overhead.
3. Select a measurement whose possible results separate competing causes.
   For a missed input, compare a physical edge, ISR entry and foreground
   consumption for the same event. Investigate the earliest missing step.
   Without a reproduction, report what the trace bounds and what remains
   a hypothesis.
4. When a fix is in scope, run the same check before and after it, then
   exercise the neighboring success path and recovery. Keep a temporary
   workaround separate from a demonstrated cause and preventive change.

## Exercise the actual code

Look for the project's test targets, build presets, CI commands or documented
scripts. Confirm working directory, toolchain and target before running them.
When no harness exists, use an isolated host check where appropriate and state
what was simulated. A board-specific timing claim needs separate evidence.

1. Validate inputs and state before I/O. Check fallible calls. Distinguish a
   valid zero from failure and acceptance from completion. Preserve the
   original failure when reporting cleanup errors. Verify when cached state
   and outputs become valid.
2. Derive expected bytes, masks and event order from the document separately
   from the implementation. Exercise production logic with the existing test
   harness. Keep the expected result independent of helpers under test.
3. Cover relevant boundaries, rejection, partial transfer, timeout, cancellation,
   late completion and a subsequent request. Verify who releases resources
   and whether recovery actually permits reuse. For ports, compare device
   transactions across adapters and verify each host's timing separately.
4. Compare the diff with the chosen style sources. Run the applicable
   formatter checks, lint, tests and target build. Name the style source and
   checks performed. State what still needs hardware evidence. A passing
   build alone cannot establish coding-standard compliance.

## Test the execution model

Delay the foreground, inject a second event during the read and clear,
stall the device and cross a counter rollover. Verify that the timeout
source advances and another service can still make progress. For a low-power
path, place a wake event immediately before sleep entry.

## Give a reproducible result

Lead with the strongest supported finding. Include file and line or symbol,
active target, trigger, effect, relevant source locator and a focused way to
verify the correction. For changes, list files, actual commands, exit
status and outcome, including skipped or flaky checks. For a requested
test procedure, give the initial state, action, expected observation,
pass criterion and next step on failure. Label proposed thresholds.
Preserve exact diagnostic text and identifiers.
Use the language of the user's own request, even when logs are in another
language. Avoid claiming that a host test verified hardware behavior.
