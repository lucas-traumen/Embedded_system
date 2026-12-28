# Compare research and identify defensible gaps

## Establish comparability first

Group sources by research question, underlying study and evaluation
conditions. Decide which differences affect the user's conclusion.

| Check | Evidence to align |
| --- | --- |
| Data and setting | Source population, sampling unit, dataset release, eligibility and collection conditions |
| Evaluation | Train and test separation, external validation, held-out groups, baseline and tuning budget |
| Outcome | Metric formula, positive class, averaging method, direction, units, denominator and time horizon |
| Resources | Hardware, precision, batch size, runtime boundaries, preprocessing and resource budget |
| Uncertainty | Number of independent observations, repetitions, interval definition and missing observations |
| Version | Preprint, final paper, correction, duplicate study or follow-up |

For qualitative work, compare setting, participant selection, coding,
contradictory cases and how interpretations were established. For theory,
align definitions and assumptions before equating results. Distinguish
empirical support from a proof or a simulation.

## Classify the comparison

- **Direct** — The relevant conditions match or can be reconciled exactly.
  Give the comparison with its source locations and uncertainty.
- **Conditional** — Some conditions differ but a bounded observation is
  useful. State which difference limits the claim.
- **Incompatible** — Present results separately. Explain what experiment,
  reanalysis or additional reporting could make them comparable.

When pooling is requested, check the effect definition, independent study
units, uncertainty inputs and overlapping data. State assumptions and justify
the chosen model. If essential inputs are unavailable, keep the synthesis
descriptive and identify the missing evidence.

### Worked example using illustrative numbers

Two methods score 80% and 84% on the same held-out cases with the same
metric. The absolute change is 4 percentage points. The relative change
is 5% because the difference of 4 is divided by the baseline of 80.
Neither calculation establishes statistical significance. A relative
change from a zero baseline is undefined.

Now suppose the 84% result used a random record split while the 80% result
held out entire participants. Losing the shared evaluation condition changes
the conclusion. Report both results with their protocols and withhold a
claim that the first method performs better on unseen participants.

## Write a synthesis

1. Begin each paragraph with the substantive question or finding. Combine
   papers on one comparison axis. Put each citation next to the supported
   clause so readers can see which source supports which result.
2. Explain agreement and apparent contradictions. Check definitions,
   sample composition, uncertainty, data overlap, negative findings and
   version differences before proposing a mechanism.
3. State a bounded gap. Distinguish a result missing from the searched
   papers from an untested idea, insufficient reporting or conflicting
   evidence. Specify the search scope before making a novelty claim.
4. Connect the gap to an actionable evaluation, such as a common held-out
   cohort or a controlled comparison with an identical resource budget.
   Label this as a proposal.

For a related-work section, organize by the design decision the literature
informs. For a comparison request, use a compact table with protocol,
outcome, source location and caveat. Include excluded or incomparable results
when they explain a misleading ranking. Avoid claims of being the first,
best or universally applicable without adequate evidence.
