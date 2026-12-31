---
name: typst-documents
description: Create editable Typst documents and PDF copies for reports, letters, invoices, and other business documents.
trigger_keywords:
- typst
- invoice
- business letter
- academic paper
- letter template
- report template
- generate a report
- create a report
- write a report
- professional CV
- business quote
- document template
- PDF template
- typeset a report
tools_required:
- write_file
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
# Typst Document Generation

## When to use
Use this skill to prepare an editable Typst document and a plain-text PDF
preview of the same content. The final typeset layout requires a Typst compiler.

## Choose a structure
| Document | Suggested sections |
|----------|--------------------|
| Letter | Sender, recipient, date, subject, body, signature |
| Invoice | Invoice number, parties, line items, tax, total, payment terms |
| Report | Title, contents, findings, recommendations, references |
| Résumé | Contact details, profile, experience, education, skills |
| Minutes | Meeting date, attendees, decisions, action items, owners |
| Quote | Scope, itemized prices, total, validity period, terms |
| Academic paper | Abstract, methods, results, discussion, references |

## Prerequisites
The PDF exporter requires `fpdf2` in the Cognithor environment. If it is unavailable,
provide the prepared content and explain how to enable PDF export.

## Workflow
1. Choose a structure from the table or follow the user's outline. Ask for
   missing information that affects the document, such as the currency or
   payment terms. Verify dates, names, and totals before preparing both versions.
2. Build self-contained Typst source using the following example as a starting
   point. Escape literal markup from the user's text. Keep imports and external
   file references out of the source.

   ```typst
   #set page(paper: "a4", margin: 2cm)
   = Project report
   == Milestones
   #table(columns: 2, [*Task*], [*Status*], [Design], [Complete])
   ```

3. Save the source with `write_file(path=path, content=source)`. Use a new
   `.typ` file in the user's workspace.
4. Prepare the preview from the same material. Use blank lines between sections
   and labeled values for table rows. Call `document_export` with plain text in
   `content`, `format="pdf"`, and a unique `filename` without a path or extension.
   The exporter does not compile Typst.

   ```text
   document_export(content="Milestones\n\nTask: Design\nStatus: Complete", format="pdf", title="Project report", filename="project-report-preview")
   ```

5. Return the paths of the editable source and PDF preview. If a step fails,
   explain which output is missing and share any successful result.
