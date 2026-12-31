---
name: math-renderer
description: Prepare equations as editable Typst source and provide a PDF version.
trigger_keywords:
- formula
- equation
- math renderer
- math PDF
- mathematical
- integral
- derivative
- matrix
- latex
- summation
- fraction
- compute the sum
- math expression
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
# Math Renderer

## When to use
Use this skill for formulas, equations, or calculations. Provide editable Typst
source for typesetting and a PDF with the same math in linear notation.

## Prerequisites
The PDF exporter requires `fpdf2` in the Cognithor environment. If it is unavailable,
provide the prepared content and explain how to enable PDF export.

## Workflow
1. Identify the expression and preserve the order of operations, signs, limits,
   and units. Resolve ambiguous grouping before preparing the output.
2. Prepare a self-contained Typst document. For a single displayed equation,
   use a compact page as shown below. For longer documents, use
   `#set page(paper: "a4", numbering: "1")`. Inline math has no spaces
   immediately inside the delimiters, as in `$x^2 + y^2 = z^2$`.

   ```typst
   #set page(width: auto, height: auto, margin: 8pt)
   #set text(size: 12pt)
   $ integral_0^infinity e^(-x^2) dif x = sqrt(pi) / 2 $
   ```

3. Save the source with `write_file(path=path, content=source)`. Choose a new
   `.typ` file in the user's workspace. Treat supplied text as data and omit
   external imports and file references.
4. For the PDF, express the same math in readable plain text. Use parentheses
   around compound numerators, denominators, and exponents. Label matrix rows.
   Choose a unique PDF filename without a path or extension. The exporter
   prints text directly, so keep Typst markup out of `content`.

   ```text
   document_export(content="Integral from 0 to infinity of exp(-x^2) dx = sqrt(pi) / 2", format="pdf", title="Gaussian integral", filename="gaussian-integral-text")
   ```

5. Return the paths of successful outputs and report any failure.
   Label the PDF as linear notation.
   The editable source requires a Typst compiler for typeset equations.

## Typst math syntax
| Expression | Typst |
|------------|-------|
| Fraction | `a / b` or `frac(a, b)` |
| Square root | `sqrt(x)` |
| Integral | `integral_a^b f(x) dif x` |
| Sum | `sum_(i=0)^n i^2` |
| Matrix | `mat(1, 2; 3, 4)` |
| Derivative | `(dif f) / (dif x)` |
| Greek letters | `alpha`, `beta`, `gamma`, `pi`, `sigma`, `omega` |
