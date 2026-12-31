---
name: math-renderer
trigger_keywords: [formula, equation, math, calculation, integral, derivative, matrix, proof, latex, calculate, sum, fraction]
tools_required: [typst_render]
category: productivity
priority: 8
success_count: 0
failure_count: 0
total_uses: 0
avg_score: 0.0
last_used: null
learned_from: [typst-integration]
---
# Math Renderer

## When to use
Use this skill when the user wants a PDF containing mathematical formulas, equations, or calculations.

## Typst math syntax

For inline math, use `$x^2 + y^2 = z^2$`.

For a displayed equation, leave a space inside each dollar sign.

```typst
$ integral_0^infinity e^(-x^2) dif x = sqrt(pi) / 2 $
```

## Symbols
| Expression | Typst |
|------------|-------|
| Fraction | `a / b` or `frac(a, b)` |
| Square root | `sqrt(x)` |
| Integral | `integral_a^b f(x) dif x` |
| Sum | `sum_(i=0)^n i^2` |
| Matrix | `mat(1, 2; 3, 4)` |
| Derivative | `(dif f) / (dif x)` |
| Greek letters | `alpha`, `beta`, `gamma`, `pi`, `sigma`, `omega` |

## Workflow
1. Identify the mathematical expression the user wants to render.
2. Convert it to Typst syntax.
3. Use `typst_render` with `#set text(font: "New Computer Modern", size: 12pt)`.
4. Use a compact layout for individual formulas. For documents, use A4 pages and numbering.
