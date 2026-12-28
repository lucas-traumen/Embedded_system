---
name: embedded-rtos
description: >-
  Write, port, debug, or review firmware and hardware drivers that use or
  are moving to an RTOS. Use for task scheduling, ISR-to-task handoff, shared
  workers, synchronization, and device ownership under a real-time kernel.
  Interrupts, DMA, or a bundled kernel alone do not establish RTOS use.
---

# RTOS Firmware

Reply in the user's language. Keep reviews and plans read-only. Follow
project instructions and preserve public APIs and generated regions.
A build does not authorize flashing or operating hardware.

**Before writing any driver code**, including snippets, ports and refactors,
read the manufacturer's datasheet for the exact part in this task. Start
with permitted sources. If the part or matching datasheet is missing,
request it and withhold driver code. Continue independent review or
diagnosis. Cite the revision and section or page.

## What to read

Resolve links relative to the file containing them. Find project inputs
in the user's workspace. Combine only the guides needed.

- Kernel selection or migration → [01 Target](references/01-target.md) for the active image and port.
- Hardware decisions → [02 Datasheet](references/02-datasheet.md) for variant, evidence and gaps.
- Code conventions → [03 Style](references/03-driver-style.md) for local APIs, names and errors.
- Driver implementation or review → [04 Driver](references/04-driver-writing.md) for transactions and recovery.
- Tasks, IRQ, queues or locks → [05 Scheduling](references/05-scheduling-and-ipc.md) for waits and handoffs.
- DMA or data loss → [06 Transfers](references/06-dma-and-streams.md) for ownership and capacity.
- Tests, diagnosis or findings → [07 Verification](references/07-verification.md) for checks and reporting.
- API change, kernel adapter or task lifecycle → [08 Change impact](references/08-change-impact.md).
- Source selection or standards review → [09 Sources](references/09-sources.md).

For driver code, read 02–04 before implementation. Check impact with 08
before changing an existing interface or callback. For queued transfers,
use 05–06 to trace ownership. Verify recovery with 07.
Verify platform calls against the installed version and symbol.
