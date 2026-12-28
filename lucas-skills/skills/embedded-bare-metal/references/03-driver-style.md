# Match the project's driver style

## Reconstruct the local conventions

Read the coding standard, applicable version and deviations, formatter,
lint rules and language settings. Where available, choose a maintained peer
from the same layer and framework. Trace one similar operation from declaration
through implementation to caller and test. Compare how it reports invalid input,
bus errors and partial results. Check its assumptions against this device.

Apply explicit rules first, then the nearest consistent precedent. Preserve
existing public names when a naming change would break callers. Keep edits
local. Avoid copying a generated file's conventions into hand-written code.

| Area | What to match |
| --- | --- |
| Structure | Directory, module boundaries, build registration, include order, visibility, header guards where used and generated regions |
| Public API | Names and prefixes, instance or handle type, parameter order, qualifiers, lengths, units, native status and callback signatures |
| Implementation | Private helper style, state ownership, allocation policy, cleanup pattern, braces, indentation and logging |
| Documentation | Local comment language and format, preconditions, units, ownership, blocking, output validity and recovery |

Reuse the existing transport interface. Keep mutable state with its device
and application policy with the caller. Avoid extra layers without a concrete
contract difference. During refactoring preserve the count, width and order
of hardware accesses, dummy reads, barriers and required delays.

## Apply the evidence to one operation

1. Find the nearest public operation with the same transfer model. Start
   from a caller if names or directory layout are unfamiliar. Follow the
   declaration to the definition and the actual bus boundary.
2. Note how it obtains the device, validates inputs, encodes lengths, handles
   resource acquisition and maps bus errors. Inspect how callers treat a
   partial result, a valid zero and a retryable failure.
3. Write the new operation in the same order where the hardware permits.
   Preserve the existing signatures and status semantics. If the hardware
   needs a different sequence, explain that difference next to the sequence.
4. Review the public declaration, implementation and one realistic call
   together. Match the project's documentation language and formatting
   in both patches and inline answers. Check included headers and build
   registration when adding files.

### Follow the local driver model

If the project separates configuration from a live handle, trace one
maintained example from declaration to deinitialization. Identify which
configuration values are copied, which references are borrowed and which
fields change at runtime. Keep bus state, pending operations and callbacks
with the existing owner. Check that a second instance cannot overwrite
the first instance's state.

For a project that uses register-level modules, keep its existing split
between board configuration, peripheral setup and application callbacks.
A neighboring handle-based module alone does not justify adding handles.
Verify initialization order against device and board requirements before
reusing a pattern. Follow [08](08-change-impact.md) for changes to owners
or registration.

### Example of precedence

A project puts the device instance last and returns a status while writing
the result through an output parameter. Use that interface for a new read
in the same module. Define what the caller can use after a short transfer.
If a public name predates a newer naming rule, keep existing callers working
unless an API migration is requested.

### Defaults for new C code

These are house defaults for choices left open by the project and framework.
For formal standards checks, use the adopted edition and applicable rules
from [09](09-sources.md). For other languages follow native conventions.

- Keep the public header self-contained. Include it first in the source.
  Keep private constants and `static` helpers local. Group fields by register
  in datasheet order and distinguish unshifted values from masks.
- Name operations with a device prefix and verb, such as `device_read_frame`.
  Put the instance first when applicable, followed by inputs and outputs.
  Use `const` for read-only inputs, fixed-width unsigned types for register
  bits, `size_t` for buffer sizes and explicit units such as `timeout_us`.
- Use four spaces, a new line for the opening function brace and same-line
  braces for control statements. Write steps in transaction order. Validate
  early and share cleanup when multiple exits release the same resource.

### Document the contract

State who owns a buffer, whether the driver copies it, when it can be reused
and which outputs are valid on error. Promise unchanged output only if the
implementation enforces it. Explain surprising sequences or calculations
beside the code with a short source locator. Avoid repeating assignments or
inventing rationale, authors, dates or compliance claims.

For a new public declaration, document valid states, units, blocking behavior
and retry conditions where they matter. For instance, distinguish a request
accepted for later execution from data already available to the caller.
Put device-specific reasons in the implementation and caller obligations
at the public interface.

Where the project uses structured documentation, match its tags and
language. Cover purpose, parameters, return status and side effects once
at the maintained declaration or definition. If a peripheral guide is in
scope, show its configuration, initialization and first use, API contract,
device-specific constraints and one diagnostic check. Verify any code in
the guide against the same evidence as the implementation.
