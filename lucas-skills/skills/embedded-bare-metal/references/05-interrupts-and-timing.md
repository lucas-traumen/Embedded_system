# Foreground and interrupt timing

Follow one event from the source through the interrupt or poll to the
foreground consumer. Find the first point where observed behavior diverges
from the required sequence. Use the sections relevant to that path.

## Can the foreground keep up?

1. Identify the deadline at each boundary. A device can overwrite a result
   before the application ever queues it. Count the time until the data is
   secured, including transfer time if the source remains unstable until then.
2. Bound the longest gap between service opportunities in the active loop.
   Include other handlers, retries, logging, critical sections, blocking I/O
   and interrupt load. Account for overlap once. Compare the worst case
   with the deadline. A fast average loop can still miss a burst.
3. If a producer stays busy, check how much work one pass consumes. Bound
   work per pass or split the operation into steps. Verify progress of a
   second service during a timeout or repeated failure.

## Can a wait finish?

Identify what advances the clock and what completes the wait. If both
depend on a masked interrupt, even a finite timeout can wait forever.
Check time units, counter width, rollover and the total retry budget. For
periodic work, check the missed-period policy. For sleep, verify which
clocks continue and trace an event between the last work check and sleep
entry against the target's wake-up rules.

## Can an interrupt lose an event?

- Trace the active vector, dispatcher and callback. Check trigger, acknowledgement
  owner, allowed access sequence, priority order and nesting against the actual
  controller documentation and errata. Check pending events during startup.
- Identify the deadline-critical action and defer other work. Avoid waiting
  on the interrupted foreground or on an interrupt that cannot run.
- Choose what must survive. A pending flag can coalesce repeated events.
  A count preserves multiplicity until overflow. Distinct payloads require
  storage before overwrite. Queuing timestamps alone cannot preserve samples
  in an overwritten register. Define overflow handling and index ownership.
- Interleave a second interrupt between the foreground read and clear. Check
  for lost updates, torn values and publishing an index before its payload.
  Verify atomicity and ordering for the target. A volatile qualifier alone
  provides no synchronization. When masking, restore the previous state,
  bound the masked interval and account for other cores and bus masters.

## Work through a missed event

Suppose a loop checks a flag, reads a sample and clears the flag. A second
interrupt sets the flag between the check and clear. Trace the flag value
and stored payload at every step. If the loop clears the newer event, decide
what the consumer actually needs.

| Requirement | Candidate handoff | Boundary to test |
| --- | --- | --- |
| Latest state | Pending indicator and stable snapshot | Update during consumption |
| Every event count | Bounded count with safe exchange | Saturation and arrival during reset |
| Every sample | Queue or capture before overwrite | Full buffer, wrap and delayed service |

Verify the synchronization method on the selected architecture. Measure
the time protected by any critical section and check that it fits the other
deadlines. Ensure event storage stays valid while the consumer is reading it.

## Distinguish delay from loss

Trace interrupt entry, capture, publication, foreground consumption and
transfer completion. If entry is late, inspect masking and higher-priority
work. If capture is timely but publication is missing, inspect the acknowledgement
and handoff. If publication is timely but consumption lags, measure the longest
blocking foreground step. Use an existing trace point when possible and
account for the time taken by instrumentation.
