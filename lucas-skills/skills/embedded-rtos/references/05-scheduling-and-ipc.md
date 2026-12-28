# RTOS scheduling and timing

Follow one request through the active kernel and port. Identify its execution
context at each step, from the triggering event to completion. Use the
sections relevant to that path.

## Is the delay in scheduling or service?

1. Match the kernel, port, API layer and effective configuration. Check how
   priorities are ordered, preemption, time slicing, core affinity and which
   tasks or services run during initialization and shutdown.
2. Trace event arrival, interrupt entry, publication, task readiness, dispatch,
   blocking, resumption and completion on a common time base. Split end-to-end
   latency into non-overlapping intervals. A task waiting on a resource needs
   a different investigation from a ready task waiting for CPU time.
3. Check the full deadline including locks, worker backlog, bus arbitration
   and retries. Track remaining time across successive waits. Verify relative
   and absolute timeout semantics, tick conversion, rounding, wraparound,
   low-power clocks and overrun policy.
4. Under load, measure queue occupancy, stack headroom, deadline misses and
   progress of lower-priority work. Check stack measurement units, sampling
   coverage and which stack callbacks actually use.

## Can the producer wake the consumer?

- Verify interrupt routing, priority, acknowledgement and nesting. Check the
  selected port's legal API calls at that priority and any required reschedule
  signal on exit. Never block in an interrupt.
- Inspect the actual primitive. Can signals coalesce, counts saturate or a
  queue fill? Does delivery copy data or just a pointer? Check the return
  value on publication failure. Ensure the payload is ready before waking a
  consumer that could run immediately, including on another core.
- Identify the context behind each callback or timer. A shared worker can
  stall when a callback waits for another job on that same worker. Check
  callback reentry and completion before submission returns.

## Can every wait make progress?

For each wait, name the resource, its owner, the operation that releases it
and what that operation needs to run. Trace lock order in normal, error and
shutdown paths. Check for cycles involving tasks, locks, work queues and
callbacks before changing priorities. Distinguish a dependency cycle from
priority inversion. Verify any inheritance or ceiling policy for this primitive.

On multicore systems verify which cores are excluded by a critical section,
how data becomes visible before a wake-up and how object destruction is
serialized with pending waiters and callbacks.

## Choose a handoff by what must survive

| Consumer requirement | Candidate mechanism | Verify in this kernel |
| --- | --- | --- |
| Latest state | Notification and protected snapshot | Coalescing and publication order |
| Every occurrence | Counting primitive | Maximum count and overflow path |
| Every payload | Copied queue item or owned buffer | Copy size, queue capacity, pointer lifetime and backpressure |
| Exclusive device access | Existing owner or supported lock | Allowed callers, lock ordering, time bound and cancellation |

### Worked diagnosis

A callback queues a second job and waits for that job to signal an event.
Read the effective worker count and trace queue acceptance, wait entry, first
job return and second job start. With one non-reentrant worker the queued job
cannot start while the callback occupies it. Raising the callback priority
leaves the dependency intact. Evaluate returning from the callback and
resuming through a completion path. Test timeout, cancellation and shutdown.

If the second job already ran, inspect the event identity, publication
result, event clearing and the lifetime of both requests before changing
the worker count. Account for logging overhead when comparing timestamps.
