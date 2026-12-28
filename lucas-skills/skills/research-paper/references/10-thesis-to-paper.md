# Turn a thesis or project report into a standalone article

## Select the article's question

Read the objectives, relevant method, main results, conclusion and any
later corrections. Identify the actual evaluation protocol and the version
of each artifact. State the strongest specific question the evidence can
answer for a specialist reader. If several questions compete, follow
the user's choice or select the one with the clearest contribution.
Give the selection rationale separately only when requested. Write from
the study team's perspective throughout the new paper.

Draft a one-sentence claim in working notes. For each part of it, locate
the closest prior work, relevant method, comparison, outcome, uncertainty
and limiting condition. Narrow unsupported claims. A useful outcome can
be a trade-off or a failed hypothesis. Keep adverse findings that change
the interpretation.

## Rebuild the argument

| Thesis material | Decision for the article |
| --- | --- |
| Motivation and several objectives | Lead with the practical or scientific constraint and one central question. Retain supporting objectives that test the same claim. |
| Long literature and theory chapters | Keep the closest evidence, definitions and assumptions necessary to evaluate the contribution. Recheck the primary sources. |
| Architecture and implementation | Explain what was inherited, what changed and how to reproduce the comparison. Retain consequential settings, exclusions and failure handling. |
| Validation and experiments | State what changed, what stayed fixed, the independent unit, measurement boundaries, baseline and metric. Distinguish exploratory selection from independent evaluation. |
| Results and appendices | Select the decisive comparison and necessary checks. Include limitations or negative results that affect the claim. Move secondary details to an allowed supplement. |
| Conclusions and future plans | Answer the article's question at the tested scope. Identify the next experiment only when it clarifies a material limitation. |

Write the methods and results against the source artifacts. Then align
the introduction and discussion. Draft the title and abstract from the
verified claim. For a request limited to an abstract or outline, do this
reasoning in notes and return only the requested deliverable.

## Preserve independence and provenance

- Keep the thesis intact when creating a paper. Use separate output files
  and a self-contained bibliography, figures and supplement when requested.
  Avoid references to missing chapters, hard-coded citation numbers or
  labels defined only in the thesis.
- Translate the scientific meaning. Define abbreviations, symbols, datasets
  and operating conditions for readers without the thesis. Check translated
  terms against the method, particularly units of analysis and aggregation.
- Trace inherited figures, tables and claims to their sources. Distinguish
  original work from reproduced material. Check the venue's rules for
  thesis reuse, previous dissemination, attribution and anonymization.
  Keep author names, contributions and declarations subject to verification.
- Read the title and abstract alone. Restore any qualification whose omission
  changes the implied population, time scale, evaluation protocol or
  deployment status. Check [publication format](11-publication-format.md)
  and [claim support](06-citations.md) as applicable.

## Worked example with fictional results

A thesis covers fabrication, an interface and a measurement study. Only
the study has a matched baseline. On the same 12 test fixtures, median
setup time fell from 50 to 35 seconds, while two fixtures needed a second
alignment. The shift-long test was planned.

A defensible paper can examine setup time and alignment retries on those
fixtures. Describe the interface features that affect timing, report both
findings and define the measurement interval. Leave shift-long performance
open. Avoid turning an untested objective into an abstract result.
