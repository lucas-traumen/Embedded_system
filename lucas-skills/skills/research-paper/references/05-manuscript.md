# Draft and revise a manuscript

## Speak as the author

Imagine the passage already typeset between the surrounding paragraphs.
Start with the claim, question or procedure the scientific reader needs.
State why a choice matters to the study. Skip advice about what the writer
should mention and commentary about the draft, prompt or source files.

Match the manuscript's voice. Use "we" for the authors' documented actions
when that convention fits. Preserve an established singular voice. When
authorship is unclear, a precise subject such as "the model" or "the
experiment" usually suffices. Attribute prior work to its actual authors.
Keep planned work prospective and distinguish it from completed procedures.

In this fictional example the team held the images and classifier fixed
to study the effect of cropping.

> To isolate the effect of cropping, we applied the same classifier to
> each of the 120 images before and after cropping.

Keep the rationale only when supported. Avoid second-person recommendations
and framing such as "Based on the notes you provided" or "The authors
should explain."

## Preserve the author's intent

Identify the deliverable, language, audience, word limit, venue and required
structure. Use the supplied template or the active manuscript as the style
reference. Read adjacent sections for notation, acronyms, terminology,
citation style, tense and voice. Keep the language of the conversation
independent of the language of the paper.

For proofreading, translation and stylistic edits, preserve the meaning,
uncertainty, numbers, units, citation scope and technical identifiers.
Do not add external claims or search for new literature unless requested
or needed for an explicit fact check. If a result is unavailable, narrow
the claim to the evidence. A missing source in the supplied materials
alone cannot establish that the authors omitted an experiment.

## Build the argument from the evidence

For original research, map every central result to the corresponding
analysis, log, figure, table or experiment record. Identify the dataset
version, configuration and evaluation protocol. Distinguish author-supplied
measurements, your calculations, prior literature and planned experiments.
Resolve conflicting values across the abstract, text and tables before
presenting any one value as final.

Use the relevant rows for the requested section. Follow the discipline's
structure for reviews, theoretical contributions or qualitative reports.

| Section | Function and evidence |
| --- | --- |
| Title | State the subject and contribution. Qualify the population or setting when essential. |
| Abstract | Give the question, actual design, main result with context and a bounded conclusion. Respect the word limit. |
| Introduction | Establish the problem, what prior work demonstrates, the remaining gap and the contribution evaluated here. |
| Related work | Compare approaches by the question they answer. Explain how limitations motivate the present design. |
| Methods | Define sampling, procedure, data versions, parameters, baselines, outcomes, analysis and exclusions in reproducible order. |
| Results | Present observations with denominators, units, variation, baseline, uncertainty and precise figure or table references. |
| Discussion | Interpret the findings, consider alternatives and compare evidence under compatible conditions. Address limits on generalization. |
| Conclusion | Answer the stated question at the demonstrated scope. Keep future work prospective. |

## Write for an international readership

Name the contribution precisely. A controlled comparison, validated dataset,
new analysis or informative negative result can be a contribution even
when the method is established. Support priority claims with the actual
literature search. Avoid expanding the claim to match the ambition of
the original project.

For English prose, follow the field's vocabulary and the manuscript's
spelling convention. Use a concrete subject and a verb that identifies
the action. Describe completed procedures in the past when appropriate.
Use the present for a definition or what a figure shows. Keep the actor
clear in active or passive constructions.

When translating, reconstruct the argument from quantities and operations.
Check whether a term means a sample, trial, subject, recording or run in
that experiment. Preserve negation, scope, certainty and the distinction
between an association and a demonstrated effect. Define abbreviations
independently in the abstract and body when required.

## Write a precise paragraph

Lead with one claim. Give the evidence supporting it, explain why it matters
for the research question and state a relevant limitation. Vary the structure
to suit the argument. Prefer concrete nouns, specific verbs and short
transitions. Avoid promotional adjectives, empty claims of novelty and
generic background that adds no context.

### Example with fictional results

A draft says that the proposed model dramatically improves reliability.
The only available measurement is a reduction in median runtime from
18 ms to 14 ms on one device. Keep the revision within that evidence.

> On the tested device, median runtime decreased from 18 ms to 14 ms.
> Reliability under sustained use was not evaluated.

Use these values only to illustrate the editing decision. If reliability
was evaluated elsewhere, verify those measurements separately before
including that claim.

## Handle artifacts and build outputs

- For figures and tables, verify the source data, axes, legends, rounding,
  uncertainty definitions, sample counts and units. Make the caption explain
  what was compared and under which conditions. Preserve attribution and
  distinguish copied, adapted and newly generated figures.
- For LaTeX, identify the entry point, active includes, engine, bibliography
  backend and build recipe. Preserve macros, labels, citation keys and
  generated-file boundaries. Keep the requested diff narrow.
- For editable documents, preserve styles, references, equation numbering,
  tracked changes and comments unless instructed otherwise. For a PDF-only
  review, anchor suggestions by page and section.
- When a build is in scope, use the project's trusted toolchain in a clean
  working copy where appropriate. Inspect the rendered document for missing
  references, clipped equations, table overflow, unreadable figures and
  broken characters. Report checks actually run.

Read the passage without the conversation. Retain scientific limitations
and citations. Omit the drafting rationale, alternative versions and
editorial notes unless requested.
