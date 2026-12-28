# Prepare thesis figures, tables, equations and the final document

## Build a readable argument

Introduce the question a visual answers before its first reference. After
the visual, explain the observation that matters and its consequence. A
short caption identifies the content, conditions, panels and essential
qualifications. Keep long derivations and production details in their
appropriate section or source records.

- **Figures.** Distinguish a design drawing, an actual setup, a simulation
  and a measurement. Check panel order, crop, axis limits, scale, units,
  legend and uncertainty. Match arrows and labels to the implemented flow.
  Keep a link between an editable original and the exported figure.
- **Tables.** Compare like conditions. Put units in headers, align values
  and match precision to the measurements. Define missing entries. Limit
  emphasis to comparable values and distinguish the best observed number
  from an established statistical difference.
- **Equations.** Motivate the quantity first. Give assumptions and the
  original source where needed. Define symbols and units near first use.
  Separate the source equation from the author's algebra and numerical
  substitution. Check dimensions, sign, precision and physical meaning.
- **Attribution.** Record the work, version, page or figure panel, reuse
  or adaptation, transformations and applicable credit. Check the original
  image before attributing it. Keep identifying details in a source log
  when the caption only needs a concise citation.

Follow the faculty template for placement, numbering and typography.
For a new technical layout without instructions, a caption below each
figure and a title above each table are reasonable defaults. Use natural
Vietnamese cross-references, consistent decimal separators and spacing
between numbers and units. Preserve the project's names for quantities.

## Work with the actual source format

For LaTeX, find the full-document entry point and active chapter selections,
language setup, engine, class, fonts and bibliography backend. Preserve file
names, macros, keys and labels. Place a float's `\label` immediately after
`\caption` when using standard numbering. Use `\ref` and `\eqref` where
supported. Keep special characters escaped in normal text. Preserve the
document's unit macros and bibliography style.

For a project already configured for XeLaTeX and latexmk, a full build
from the document root can use the following command. Set `MAIN_TEX` to
the project's entry filename. Use the project's own recipe when different.

```sh
latexmk -xelatex -interaction=nonstopmode -file-line-error "$MAIN_TEX"
```

Check the bibliography backend log, unresolved labels and citations,
duplicate labels, missing glyphs, overfull lines and float warnings.
In Vietnamese builds, preserve any local bibliography language file and
quotation style declarations. If the log warns about language fallback,
inspect a quoted article title and the printed bibliography labels.
Question marks around titles or raw field names can survive a clean
citation-key check. Include the required localization files when moving
the document to another machine.
The [citation guide](06-citations.md) covers checking the active build's
keys. A chapter preview can hide numbering and bibliography problems.

For Word, keep heading levels, section breaks, page-number transitions,
captions, cross-reference fields, styles, comments and tracked changes.
Update generated lists and fields when editing is authorized and the tool
supports it. For PDF-only feedback, identify the page and exact passage.

## Inspect the finished pages

When a build or export is in scope, inspect the affected pages plus the
contents, figure and table lists, references and appendix transitions.
Check Vietnamese diacritics, font substitution, math glyphs, column or
page breaks, captions separated from floats, and actual-size legibility.
Distinguish source inspection, successful compilation and visual checks
in the handoff. Report any step that could not be completed.
