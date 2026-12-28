# Task handoff, DMA and stream capacity

## Follow one buffer

Use the actual transfer descriptor, length, producer and consumer. Trace
one complete cycle from storage allocation to the next use of that same
memory address. Record who can read or write at each transition.

## When is a transfer really finished?

Separate submission, data movement, peripheral completion, notification and
release. Identify which event permits buffer reuse, bus release and restart.
A timeout can end a wait while hardware still owns memory. Trace a rejected
submission, partial result, abort, late completion and next request. Verify
that an old callback cannot complete a new operation. An ID check can reject
a stale notification while old hardware writes still reach a reused buffer.
Verify both request identity and the last possible write before reuse.

For DMA, check reachable memory, alignment, size limits, descriptor lifetime
and copying or mapping behavior. For noncoherent memory, identify who handles
visibility in each direction. Check the platform's synchronization API and
shared cache lines before prescribing cache operations.

When a queue carries a pointer, identify the actual storage it references.
Check who owns it after a failed enqueue, cancellation, task exit and a
late completion. Account for a consumer running immediately on another core
before the producer has finished publishing the contents.

## Reconstruct capacity

- Compute wire time with actual framing, overhead, gaps and retries. Compare
  sustained service with demand and check bursts separately.
- For each buffer, start with its occupied slots. Track arrivals and removals
  in time order. Compare peak required occupancy with usable capacity.
  Account for any slot reserved to distinguish full from empty. Check
  whether the system drops, overwrites or applies backpressure. Verify
  how loss is reported and whether the backlog can drain after the stall.
- Separate packet gaps from sample gaps. Check variable payload sizes,
  sequence wrap, session resets and reordering before adding loss counts.

Use available traces or a focused measurement. Distinguish observed maxima
from proven bounds. Include timestamp resolution and instrumentation cost
when they could change the conclusion.

### Worked trace with hypothetical counts

A buffer has five usable entries. Two are occupied before a burst.

| Event | Occupied after event | Consequence |
| --- | --- | --- |
| Three arrivals | 5 | Full |
| One removal | 4 | One slot free |
| Two arrivals | 5 | One arrival cannot fit under a drop-newest policy |

Peak demand without loss was six usable entries. Check the actual behavior
when full. A producer that blocks or overwrites the oldest entry has different
consequences. Increasing capacity handles this burst only if the backlog can
drain before later bursts.

## Verify a proposed fix

Replay the same arrival and service order with full, empty and wraparound
cases. Then time out one transfer, start another as permitted by the API and
deliver the old completion late. Check the bytes, completion identity, error
counts, final ownership and whether the next request still progresses.
