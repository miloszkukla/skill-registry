---
name: contract-review
description: Review contract terms, deadlines, obligations, and risks with references to the original clauses.
trigger_keywords:
- contract
- terms and conditions
- notice period
- liability clause
- non-disclosure
- nondisclosure
- an NDA
- the NDA
- NDA review
- service level agreement
- SLA review
- service agreement
- rental agreement
- employment agreement
- my NDA
- our NDA
- this NDA
- an SLA
- the SLA
- my SLA
- this SLA
tools_required:
- media_extract_text
- analyze_document
- search_memory
- vault_save
category: legal
priority: 6
success_count: 0
failure_count: 0
total_uses: 0
avg_score: 0.0
last_used: null
learned_from:
- initial-setup
---
# Contract Review

## When to use
Use this skill when the user wants a review of a contract, terms and conditions, a nondisclosure agreement (NDA), or a similar document.

**Typical requests**
- "Review this contract."
- "What do the terms and conditions say?"
- "Are there any risks in the contract?"
- "What are the notice periods?"
- "Is the NDA okay?"

## Prerequisites
- The path to the contract (PDF, DOCX, or TXT)
- Optionally, the contract type and any issues that need special attention

## Important disclaimer
Always display this disclaimer at the beginning of the analysis.

> This review is a preliminary assessment only. It is no substitute for legal advice. Consult a lawyer for a formal legal opinion.

## Workflow

### 1. Extract the text
Use `media_extract_text` to extract the contract text from the document.
For scanned PDFs, tell the user that optical character recognition (OCR) is required.

### 2. Identify the contract type
Classify the contract by its content.
- **Employment contract** — compensation, working hours, termination, and noncompete clauses
- **Rental agreement** — rent, additional charges, termination, and renovations
- **Service agreement** — services, fees, liability, and termination
- **NDA** — scope, duration, contractual penalties, and exceptions
- **Service level agreement (SLA)** — availability, response times, contractual penalties, and escalation
- **Purchase agreement** — subject matter, price, warranties, and right of withdrawal
- **License agreement** — scope, duration, fees, and usage rights
- **Other** — general analysis

### 3. Review seven aspects of the contract
Use `analyze_document` with the contract path, `analysis_type="risks"`, and
`language="en"` to identify potential issues. Check the findings against the actual clauses.

#### A. Parties and term
- Who are the parties to the contract?
- When does the contract start and end?
- Does it renew automatically? If so, under what conditions?

#### B. Core services and obligations
- What must each party deliver?
- Are the deliverables specific and measurable?
- Do any clauses allow changes to the services?

#### C. Fees and costs
- Total costs, including one-time and recurring charges
- Payment terms and due dates
- Price adjustment clauses, such as those tied to inflation or an index
- Hidden costs for setup, termination, or extras

#### D. Termination and exit
- Notice period for ordinary termination
- Grounds for extraordinary termination
- Consequences of termination, including return of property, severance, and data handling
- Minimum term or lock-in period

#### E. Liability and risks
- Are the limits on liability reasonable?
- What triggers contractual penalties, and how much are they?
- What warranties and warranty exclusions apply?
- Is there a force majeure clause?
- What insurance is required?

#### F. Data protection and confidentiality
- Compliance with the GDPR if personal data is involved
- Scope and duration of confidentiality clauses
- Whether a data processing agreement (DPA) is required
- Whether data is shared with third parties

#### G. Problematic clauses
Check specifically for the following red flags.
- Unilateral rights to amend the contract ("may change at any time")
- Overly broad severability clauses
- Automatic renewal combined with a long notice period
- Noncompete clauses without compensation for the restricted period
- Clauses designating a foreign court as the venue for disputes
- Arbitration clauses that preclude recourse to the courts
- Prohibitions on assignment or requirements to obtain consent before assignment

### 4. Assess the risk
Assign an overall risk rating.
- **LOW** — Standard contract with fair terms
- **MEDIUM** — A few problematic clauses that are open to negotiation
- **HIGH** — Several red flags warrant review by a lawyer
- **CRITICAL** — Serious risks warrant a recommendation against signing

### 5. Format the results
```
## Contract Review: {Document name}

> DISCLAIMER: This review is a preliminary assessment only. It is no substitute for legal advice. Consult a lawyer for a formal legal opinion.

### Contract type: {Type}
Parties: {A} and {B} | Term: {X} | Notice period: {Period}

### Summary (3 sentences)
{Main points}

### Risk rating: {LOW/MEDIUM/HIGH/CRITICAL}

### Red flags
- [Clause X, page Y] {Issue} — {Recommended action}

### Key deadlines
| Item | Deadline | Notes |
|------|----------|-------|
| Termination | ... | ... |

### Recommendation
{Recommend a specific action — sign, negotiate, or decline}
```

### 6. Save to the vault (optional)
If the user requests a copy in the vault, use `vault_save` to archive the review in the `contracts` folder.
Tag it with the contract type, parties, and risk rating.

### 7. Compare with a previous contract (optional)
Use `search_memory` to find any similar contracts and highlight the differences.

## Common pitfalls
- Always display the disclaimer and avoid giving legal advice.
- Identify the clauses without speculating about their legal consequences.
- For contracts in another language, identify the language, provide an English translation if needed, and flag possible translation errors.
- Warn the user that OCR on scanned PDFs can produce inaccurate results.

## Quality criteria
- The review opens with the disclaimer.
- It covers all seven aspects of the contract.
- Each finding cites a specific page or clause.
- The review clearly explains its risk rating.
- It recommends whether to sign, negotiate, or decline.
