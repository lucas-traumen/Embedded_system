# Implement a kernel-integrated driver operation

Use the verified part documentation and project conventions selected for
this task. If either a device requirement or a platform operation is unclear,
identify which action depends on it before implementing that action.

## Choose the owning layer

| Responsibility | Locate the existing owner |
| --- | --- |
| Pin selection, power, reset and clocks | Board or platform initialization |
| Bus configuration, transfer primitives and completion | Controller driver or transport adapter |
| Opcodes, register fields, sequencing and conversions | Device driver |
| Sample policy, retries across requests and user-visible behavior | Application or service |

Use these responsibilities to inspect existing code. A single module may
already handle several of them. Keep the protocol reusable when changing
hosts. Verify both the bus contract and the controller implementation for
a port.

## Define one transaction

Write down the precondition, ordered actions, completion event, resulting
state and recovery action. Check the entries relevant to the request.

- **Registers** — Check bank, address, width, reset state, legal encodings,
  reserved bits, read side effects, write-one-to-clear bits and readback mask.
  Confirm whether read-modify-write is legal. For an acknowledgement,
  test with two flags asserted and check that the unrelated one survives
  when the device supports selective clearing.
- **Wire format** — Confirm address representation, byte and bit order, bus
  mode, framing, dummy cycles and transaction boundaries. If a command and
  payload must stay contiguous, check how the host splits transfers and
  whether chip select or a repeated start matters. Test framing and bytes.
- **Timing and startup** — Verify power, clocks, pin setup, reset sequence,
  readiness, settling and recovery. Identify who performs each step. Check
  table headings, units, operating conditions and minimum, typical and maximum
  columns. Inspect the page image when extraction obscures a diagram or table.
- **Derived values** — Show the limiting clock, units, rounding and margin
  for calculated delays. Distinguish guaranteed limits, typical values,
  measurements and project choices such as retry budgets.
- **Payload** — Check signedness, alignment, scale, saturation and invalid
  codes. Decode explicit wire widths without assuming native struct layout.

## Make ownership explicit under the kernel

- Identify allowed callers, sleep rules, timeout units and callback context,
  including before scheduler startup and during shutdown. Check for inline
  completion before submission returns.
- Reuse serialization provided by the framework. Trace locks through submission,
  waiting and completion. Give a dedicated task a concrete responsibility
  before adding the extra handoff. Keep kernel objects out of portable device
  logic when the framework permits.
- Specify who owns each pending request and its buffers. A caller timing out
  can leave the transfer active. Identify the signal that confirms quiescence
  before reuse, destruction or a new request.

## Protect state across failures

| Observation | Decision to verify |
| --- | --- |
| Request rejected before starting | No outstanding transfer, no leaked resource, caller receives the documented status |
| Only part of a command was sent | Which device state may have changed and whether the command is safe to retry |
| Device accepted the write but confirmation failed | How to mark cached state uncertain and recover using a permitted read or reinitialization |
| Data is short or invalid | Which bytes can be exposed and whether outputs must remain unchanged |
| Abort requested | Which event confirms the bus, callback and buffer can be reused |

### Worked decision

A device requires a command and response under continuous bus framing.
Inspect whether the existing host API keeps that boundary across segments.
If it releases the bus between calls, use a documented combined transaction
when available. Verify the command, response length and framing transitions
with an independent trace. Inject a failure between segments and show that
the next request starts from a known state.
