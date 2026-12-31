# Cognithor Community Skill Registry

Public registry for community-contributed Cognithor skills.

## Structure

- `registry.json` — Skill index (name, version, hash, publisher)
- `publishers.json` — Verified publisher identities and trust levels
- `skills/<name>/` — Instructions, manifest, and any standalone tools for a skill

## Installation notes

The Cognithor community installer downloads `skill.md` and `manifest.json`.
Use the [Reddit Lead Hunter instructions](skills/reddit-lead-hunter/skill.md)
to run its optional Python client from the complete repository.

The PDF skills use Cognithor's `document_export` tool, which requires
`fpdf2`. Math Renderer and Typst Documents also produce editable `.typ`
files. To typeset one with the [Typst CLI](https://typst.app/), run
`typst compile document.typ document.pdf` with the appropriate filenames.

## Validation

From the repository root, use a Python virtual environment and run

```bash
python -m pip install PyYAML -r skills/reddit-lead-hunter/requirements.txt
python -m pytest -q
```

The tests check the index, manifests, Markdown headers, content hashes,
trigger phrases, and Reddit client. Reddit and model responses are mocked.
The installer test also runs when Cognithor is importable. To run it against
a Cognithor source checkout, use its development environment with the
dependencies above and its `docs/integrations/catalog.json` present.

```bash
PYTHONPATH=/path/to/cognithor/src python -m pytest -q tests/test_registry.py
```

This test loads the registry from local files, installs every skill into a
temporary directory, and checks example requests with the actual matcher.
The reference implementation is [Cognithor 78212af](https://github.com/Alex8791-cyber/cognithor/tree/78212af5396fd42cb7103b9edfe9b2e57909aac5).

## Publishing a Skill

Use a unique English directory name and the same ID in the header, manifest,
and registry. Keep the tool declarations and trigger phrases in sync. After
editing `skill.md`, update both `content_hash` fields with the SHA-256 digest
of the file's UTF-8 bytes and add a routing example in `tests/test_registry.py`.

See the [Cognithor documentation](https://github.com/Alex8791-cyber/cognithor) for details on creating and publishing community skills.
