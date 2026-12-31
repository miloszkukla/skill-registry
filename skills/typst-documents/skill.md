---
name: typst-documents
trigger_keywords: [typst, pdf, report, invoice, letter, academic, template]
tools_required: [typst_render, template_list, template_render]
category: productivity
priority: 3
success_count: 0
failure_count: 0
total_uses: 0
avg_score: 0.0
last_used: null
learned_from: [typst-integration]
---
# Typst Document Generation

## When to use
Use this skill to create high-quality PDF documents such as reports, letters, invoices, and academic papers.

## Available templates
| Template | Purpose | Variables |
|----------|---------|-----------|
| Letter | Formal business letter | 9 |
| Invoice | Itemized invoice | 9 |
| Report | Structured report with a table of contents | 6 |
| Résumé | Professional CV | 8 |
| Minutes | Meeting minutes | 9 |
| Quote | Business quotation | 12 |

## Workflow
1. List the available templates with `template_list`.
2. Use `template_render` to fill in the selected template and compile it to PDF.
3. For a custom document, pass your own Typst code to `typst_render`.

## Basic syntax
```typst
#set page(paper: "a4", margin: 2cm)
= Title
== Section
Text. *Bold.* _Italic._
#table(columns: 2, [A], [B], [1], [2])
```
