# Connect the design, method and findings

## Choose evidence that supports the exact sentence

| Claim | Inspect | Limit of that evidence |
| --- | --- | --- |
| Physical mechanism or established method | Original study or authoritative reference, relevant equation and conditions | A general mechanism alone does not establish its effect in this experiment. |
| Component rating or timing bound | Exact part, datasheet or manual revision, operating conditions and table or section | Distinguish typical values, guaranteed bounds and selected settings. |
| Implemented design | Active schematic, source, build configuration or procedure for the tested revision | Identify which configuration was actually used before claiming behavior. |
| Observed operation | Measurement file, instrument settings, logs, time window and observation point | A simulation, host test and measurement on the prototype support different claims. |
| Statistical or model result | Dataset release, split, preprocessing, runs, comparison and aggregation | Repeated observations from one unit may be dependent. |
| Planned extension | Approved plan and proposed acceptance criterion | Report as future work until the result exists. |

For each changed claim, record the source location and relevant version.
If an older run gives a better number, establish which protocol answers
the present question. Retain historical comparisons under their own
conditions. Never combine measurements from incompatible revisions into
one account of a working system.

## Explain implementation in the methods chapter

1. Introduce the use case and the measurable or functional requirement.
   Show the complete architecture before individual blocks.
2. Follow the path taken by a signal, specimen, record or decision. Explain
   each function, input, transformation and output. Include implementation
   details that explain a choice, affect reproducibility or can cause a
   failure. Keep long inventories and routine configuration in appendices.
3. Connect a choice to a constraint. If a numerical design target comes
   from a calculation, state the inputs, assumptions, units and rounding.
   Keep its prediction distinct from a measured value.
4. Explain the check for each requirement, including the reference value,
   measurement boundary, duration, comparison and acceptance rule where
   defined. Never invent a threshold after seeing the outcome.
5. For learning or statistical pipelines, identify the independent unit,
   assignment to groups, data available for fitting, calibration and
   evaluation, the aggregation order and how missing data were handled.

## Write the corresponding results

Open with the setup needed to interpret the observation. State the result
beside its unit, denominator and comparison. Explain the important variation
or exception. Describe which inference remains open and why. Use the table
for detailed rows. Keep a failed trial when it changes the conclusion.

### Worked example with fictional evidence

A sender is configured for 100 records per second. The receiver stores
5,940 records over 60 seconds on its own clock. The measured receiver rate
is 99 records per second. Without a synchronized interval or sequence
information, the difference from the nominal rate cannot establish that
60 records were lost. A follow-up test could match sender sequence numbers
to receiver records over the same interval.

In the methods chapter, define the rate calculation and clocks. In results,
give the count, duration and observed rate. In the conclusion, limit the
finding to receiver throughput and retain loss detection as an open task.

### Separate evidence streams

When a project has both public data and local measurements, explain the
role of each. Keep evaluation on a public benchmark separate from a test
on the deployed system. Likewise, a repeated trial on one unit or in one
session cannot by itself establish performance on new units or later
sessions. Name the missing comparison before suggesting the next test.
