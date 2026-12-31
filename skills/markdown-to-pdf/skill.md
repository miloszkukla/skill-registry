---
name: markdown-to-pdf
trigger_keywords: [markdown, md, convert, pdf, export]
tools_required: [typst_render]
category: productivity
priority: 2
success_count: 0
failure_count: 0
total_uses: 0
avg_score: 0.0
last_used: null
learned_from: [typst-integration]
---
# Markdown to PDF Conversion

## When to use
Use this skill when the user wants to turn Markdown text into a high-quality PDF.

## Converting Markdown to Typst
| Markdown | Typst |
|----------|-------|
| `# Title` | `= Title` |
| `## Section` | `== Section` |
| `**bold**` | `*bold*` |
| `*italic*` | `_italic_` |
| `- Item` | `- Item` |
| Tables | `#table(columns: N, ...)` |

## Workflow
1. Convert the Markdown syntax to Typst.
2. Set the page size and margins with `#set page(paper: "a4", margin: 2cm)`.
3. Generate the PDF with `typst_render`.
