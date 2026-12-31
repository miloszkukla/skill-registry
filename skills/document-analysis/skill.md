---
name: document-analysis
description: Extract text and summarize key findings, risks, and action items from an existing document.
trigger_keywords:
- document analysis
- analyze this document
- analyze a document
- review this document
- summarize this document
- summarize the document
- summarize a PDF
- summarize this PDF
- summarize the PDF
- what's in the PDF
- analyze this PDF
- analyze a PDF
- evaluate the quote
- review the report
- DOCX
- summary of the report
- summary of this document
- summary of the PDF
- summary of this PDF
- summarize the report
- analyze the document
- analyze the PDF
- analysis of a document
tools_required:
- media_extract_text
- analyze_document
- vault_save
category: analysis
priority: 5
success_count: 0
failure_count: 0
total_uses: 0
avg_score: 0.0
last_used: null
learned_from:
- initial-setup
---
# Document Analysis and Summary

## When to use
Use this skill when the user wants an analysis, summary, or evaluation of a PDF, DOCX, HTML, or TXT document.

**Typical requests**
- "Analyze this document."
- "Give me a summary of this document."
- "What's in the PDF?"
- "Evaluate the quote."
- "Review the report."

## Prerequisites
- The path to the document
- Optionally, the type of analysis the user wants (full analysis, summary, risks, or action items)

## Workflow

### 1. Extract the text
Use `media_extract_text` to extract the document's text.
If the result is very short or mentions OCR, tell the user that the document may be a scanned PDF and may require optical character recognition (OCR) software.

### 2. Identify the document type
Use the content to determine the document type.
- **Contract** — legal agreements, clauses, and parties
- **Quote** — prices, services, and terms
- **Report** — analysis, findings, and recommendations
- **Meeting minutes** — attendees, decisions, and tasks
- **Invoice** — line items, amounts, and due dates
- **Letter or correspondence** — sender, recipient, and purpose
- **Other** — general summary

### 3. Prepare a structured analysis
Use `analyze_document` with the document path and `language="en"` only when
the configured model runs locally. Otherwise, prepare the analysis manually
from the extracted text. Organize it into the six sections below.

#### Summary
Capture the main point of the document in two or three sentences.

#### Key points
List up to seven points in order of importance.

#### Risks and concerns
Assign each risk a severity level.
- **HIGH** — requires immediate action
- **MEDIUM** — needs attention
- **LOW** — for information only

#### Action items
List specific actions and assign each a high, medium, or low priority.

#### Decision log
- Decisions already made
- Decisions still pending

#### Metadata
- Document type
- Date, if available
- Parties involved
- Page count or length

### 4. Save to the vault (optional)
Only if the user requests archiving, use `vault_save` to save the analysis.
- Save it in the `research` folder.
- Tag it with the document type and relevant keywords.
- Record the original file path as the source.

### 5. Identify key entities
Include important people, companies, amounts, and dates in the analysis so they are easy to retrieve.

## Common pitfalls
- **Scanned PDFs** — If `media_extract_text` returns little or no text, tell the user that OCR is required.
- **Legal documents** — Always end analyses of contracts, terms and conditions, and other legal texts with the sentence “This automated analysis is no substitute for legal advice.”
- **Large documents** — Warn the user that the system truncates text longer than 15,000 characters.
- **Confidentiality** — Process documents locally only. Never upload them to the cloud.

## Quality criteria
- All six sections are clearly organized.
- Action items are specific and actionable.
- The analysis explains each risk rating.
- Legal and financial documents include a disclaimer.
