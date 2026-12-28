# Verify claims, references and bibliography keys

## Check the source and the claim separately

1. Locate each material assertion, value, quotation, figure or attribution.
   Identify which part of the sentence each citation is intended to support.
   Split compound claims when different sources support different clauses.
2. Resolve the bibliographic identity. Match title, contributors, year,
   venue, article number or page range and persistent identifier to the
   publisher or repository record. Check the exact version read.
3. Open the relevant passage, table, figure or supplement. Record a precise
   locator, conditions, units and qualifications. Verify quotations directly
   against the text. A search snippet or registry record cannot establish
   that the cited result was reported.
4. Grade support as direct, partial, conflicting or insufficient. For a
   partial match, narrow the sentence or mark the unsupported clause.
   If access is limited, identify the level of evidence and the missing
   source. Keep unresolved entries visible in review notes.

A useful audit row gives the manuscript location, claim, citation key,
source version and locator, support judgment and smallest correction.
Differentiate a metadata discrepancy from a valid reference attached to an
unsupported claim.

## Recover bibliographic information

Use the approved library or publisher first. When public lookup is permitted,
[Crossref metadata](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
can help locate a candidate DOI. Verify the returned work against the actual
article before accepting it. Check the publisher's record, notices and
[Crossmark](https://www.crossref.org/services/crossmark/) where available
for corrections, retractions or later updates. Absence of a status indicator
leaves the status unconfirmed.

A missing DOI is preferable to a guessed one. Preserve an appropriate stable
publisher or repository identifier for works without a verified DOI. Do not
transfer a final article's page numbers to a preprint. If only a secondary
account is available, identify the source actually read and qualify the
claim accordingly.

## Integrate with the manuscript

Keep the project's bibliography manager, citation style and existing keys.
Compare imports with existing entries by identifier, normalized title,
authors and publication type. Preserve author order, name particles, group
authors, capitalization that carries meaning and characters supported by
the document's engine. Follow the active format for in-text placement and
bibliography sorting. Avoid manual renumbering of generated citations.

## Optional offline LaTeX key check

Use [check_citations.py](../scripts/check_citations.py) for a completed or
attempted LaTeX build with generated citation records. It uses Python 3.8+
and the standard library. It reads files locally and never edits the paper.

1. Find the current build directory and identify the bibliography backend.
   Use the root `.aux` for BibTeX or `.bcf` for Biber. Check that the files
   cover the intended chapters. Compare the supplied `.bib` files to the
   bibliography names in the build record and backend log. Resolve different
   paths or basenames before treating a missing key as a manuscript defect.
   A stale or partial build only establishes partial coverage.
2. Resolve the active skill's `SKILL.md` and use its parent to locate the
   helper. In the shell example, assign `SKILL_FILE`, `BUILD_RECORD` and
   `BIB_FILE` to the full paths discovered in this session. Supply additional
   bibliography files as separate arguments if needed.

```sh
skill_dir=$(dirname "$SKILL_FILE")
python3 "$skill_dir/scripts/check_citations.py" "$BUILD_RECORD" "$BIB_FILE"
```

3. Check output against the backend log and rendered bibliography. Status
   `0` means the inspected literal keys matched without duplicate declarations.
   Status `1` means a missing or duplicate key needs review. Status `2` means
   incomplete input or execution. The script follows included auxiliary
   files under the build directory and checks the union of the supplied
   bibliography keys. If an entry is nested in `@comment`, check whether
   the active backend rendered it. The helper reports this as incomplete.
4. Inspect aliases, inheritance, generated entries, separate reference
   sections and wildcard inclusion with the actual backend. The helper
   recognizes conventional line-start BibTeX declarations. Use the actual
   bibliography backend for complete parsing. Verify DOI identity, citation
   relevance, source authenticity and the manuscript build separately.

When only a draft or PDF is available, check claims and entries manually.
Keep any unavailable tooling separate from the substantive audit.
