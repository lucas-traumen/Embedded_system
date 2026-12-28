# Query an existing Python RAG library

Use this adapter only for a trusted library that exposes `python -m rag.query`.
Other implementations can use the [general workflow](08-rag.md).

## Locate the installation

Find the library root from the user's configuration, project source map or
active environment. It contains the `rag/query.py` module and the project's
runtime dependencies. Use the library's Python environment. If it provides
`.venv-rag`, its Python executable is one option. The library, published
documents and index can live outside the skill.

In a shell, set `RAG_ROOT` to that library root and `RAG_PYTHON` to its
interpreter or the command for an already activated environment. These are
shell variables for the examples. Resolve them on the current machine.
If already at the library root with its environment active, run
`RAG_ROOT="$PWD"` and `RAG_PYTHON=python` in the same shell.
Do not copy keys, private paths or environment files into this skill.

```sh
(cd "$RAG_ROOT" && "$RAG_PYTHON" -B -m rag.query --help)
```

Confirm that the installed command supports `--retrieve-only` and each flag
you intend to use. Check the configured corpus, collection and index belong
together. This implementation accepts `RAG_CORPUS_DIR`, `RAG_COLLECTION`
and `RAG_INDEX_DIR`, or `--corpus`, `--collection` and `--index-dir`.
Keep the configured defaults when they match the request.

## Retrieve without calling a generation backend

Set `QUERY` to a focused search string. For a single paper, obtain `DOC_ID`
from its published `manifest.json` entry. An empty document filter can
broaden the search. This example requires a nonempty ID. For an approved
collection-wide query, omit the document filter and its value.

```sh
(cd "$RAG_ROOT" && "$RAG_PYTHON" -B -m rag.query \
  --retrieve-only --no-rerank --top-k 6 --doc-id "${DOC_ID:?Set DOC_ID}" -- "$QUERY")
```

| Filter | Meaning |
| --- | --- |
| `--doc-id` | Exact published `document_id`. Check the matching path and version. |
| `--doc` | Subject folder name or ID. This may include many papers. |
| `--file` | Case-insensitive substring of the path. Check for ambiguous matches. |
| `--source-id` | Source identifier recorded by this library, such as a file stem or Drive ID. |

`--show-hits` alone can still call a generation backend. Keep
`--retrieve-only` for evidence collection. This flag controls generation.
Local retrieval can still load models or refresh a cache. For strictly
offline or read-only work, verify those constraints separately. If
necessary, use the offline helper on permitted files.

## Interpret the response

- Each ranked entry shows a score, a corpus-relative path, a page hint or
  range and a preview. In this implementation the preview is limited to
  500 characters. Resolve the entire path, including spaces, under the
  approved corpus. Match it to the manifest, check the source version and
  open the original paper. A `?` page needs independent location.
- The normal hybrid search combines keyword and dense rankings. If a
  warning reports that the index is behind the published corpus and BM25
  was used, record keyword-only coverage. Try exact terminology and verify
  the published version. If the warning persists, check the manifest ID
  against the Markdown front matter and the index record. The indexer can
  use a filename stem when `document_id` is missing. Report any mismatch
  and leave repairs to a separate maintenance task.
- A retrieval header without entries is an empty result. Check the query
  and filters within the allowed scope. A missing index, mismatched hash
  or failed command is a retrieval problem. Report it separately from
  a successful search with zero hits.
- Return to [source verification](08-rag.md#verify-before-writing) before
  turning a preview into a manuscript claim.
