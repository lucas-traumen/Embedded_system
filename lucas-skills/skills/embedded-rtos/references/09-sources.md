# Select the governing source

Start with the project's source policy. Open only references relevant to
this target. An online manual may describe a different release. Use the
installed version, local errata and exact device variant to resolve details.

## Evidence by decision

| Decision | Primary evidence |
| --- | --- |
| Register, transaction, sequence or delay | Manufacturer datasheet and any delegated reference manual plus applicable errata. Follow [02](02-datasheet.md). |
| Board connection or option | Selected assembly, schematic, package drawing, clock source and effective pin configuration |
| Compiled behavior | Build options, selected SDK or HAL, headers, implementation, link map and actual image |
| Driver layout and documentation | Project standard, maintained peer and its public callers. Use [03](03-driver-style.md) for gaps. |
| Observed outcome | A trace or test on the claimed path, with its observation point, setup and limitations |

## Kernel examples

Use the API layer that the caller actually reaches. Confirm the selected
port, scheduler configuration and callback context before prescribing calls.

- [Arm CMSIS-RTOS2 message queues](https://arm-software.github.io/CMSIS_6/latest/RTOS2/group__CMSIS__RTOS__Message.html) covers queue
  operations. Verify timeout, copy and interrupt restrictions against
  the installed wrapper and underlying kernel.
- [FreeRTOS on Cortex-M](https://www.freertos.org/Documentation/02-Kernel/03-Supported-devices/04-Demos/ARM-Cortex/RTOS-Cortex-M3-M4) is a port-specific starting
  point for interrupt priorities. Use the port bundled with the image
  for priority encoding and interrupt-safe API selection.
- [Zephyr workqueues](https://docs.zephyrproject.org/latest/kernel/services/threads/workqueue.html) covers submission, scheduling
  and cancellation. Check the worker chosen by the application, release
  and configured concurrency.

For another kernel, find the declarations, implementation and versioned
port manual governing the equivalent primitive. Keep each API's contract
with that API.

## Coding standards

Use [BARR-C:2018](https://barrgroup.com/sites/default/files/barr_c_coding_standard_2018.pdf) for a project that adopts its
embedded C conventions, [SEI CERT C (2016)](https://www.sei.cmu.edu/library/sei-cert-c-coding-standard-rules-for-developing-safe-reliable-and-secure-systems-2016-edition/)
for applicable C coding rules, or the project's adopted edition of
[MISRA C](https://misra.org.uk/misra-c/). These are optional sources for different review
questions. Use the agreed edition, amendments and documented deviations.
If only an overview is accessible, identify the unverified rule.

For each standards finding, give the edition and rule ID, the affected
location, the triggering case and how to verify the correction. Separate
a house preference from a rule violation. A focused review cannot certify
whole-project compliance.

## Workflow references

[Embedded Skills](https://github.com/rovinax/embedded-skills) provides examples of driver
organization and C style. [GitNexus](https://github.com/abhigyanpatwari/GitNexus) informs
the optional dependency analysis in [08](08-change-impact.md).
[Skills for Real Engineers](https://github.com/mattpocock/skills) provides examples of
reproduction and behavior-based testing. The project workflows
`incident-review-guide` and `process-doc` inform [07](07-verification.md)
on timelines, checks and failure branches. The procedures are included
here so these other skills need not be installed. Use device and platform
documentation for hardware or API claims.
