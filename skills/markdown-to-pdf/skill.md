---
name: markdown-to-pdf
description: Turn Markdown headings, lists, and tables into a readable PDF with a title and paragraphs.
trigger_keywords:
- markdown to pdf
- markdown as pdf
- export markdown
- .md to pdf
- markdown
tools_required:
- document_export
category: productivity
priority: 4
success_count: 0
failure_count: 0
total_uses: 0
avg_score: 0.0
last_used: null
learned_from:
- typst-integration
---
# Markdown to PDF Conversion

## When to use
Use this skill to turn Markdown text into a readable PDF with a title and paragraphs.

## Prerequisites
The PDF exporter requires `fpdf2` in the Cognithor environment. If it is unavailable,
provide the prepared content and explain how to enable PDF export.

## Workflow
1. Use the first top-level heading as the title when it identifies the document.
   Omit that heading from the body to avoid printing it twice.
2. Prepare plain text for the PDF. Separate paragraphs and section headings with
   blank lines. Preserve list order and indentation, keep code literal, and
   include link destinations after their labels. Turn each table row into
   labeled values so the columns stay clear in a proportional font.
3. Call `document_export` with the body in `content`, `format="pdf"`, an optional
   `title`, and a unique `filename` without a path or extension.

   ```text
   document_export(content="Completed\n\n- Checked the totals\n- Filed the report", format="pdf", title="Weekly update", filename="weekly-update-2026-03-06")
   ```

4. Return the PDF path reported by the exporter. If export fails, report the
   error and provide the prepared text.

## Formatting limits
The exporter prints text directly. It does not interpret Markdown or Typst.
If the user needs exact typography, explain the limitation and offer editable
Typst source in the response. Escape literal markup in the supplied text.

| Markdown | Typst |
|----------|-------|
| `# Title` | `= Title` |
| `## Section` | `== Section` |
| `**bold**` | `*bold*` |
| `*italic*` | `_italic_` |
| `- Item` | `- Item` |
| Two-column table | `#table(columns: 2, [A], [B], [1], [2])` |
