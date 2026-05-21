# Numerical Analysis Plan

## Scope

This book covers numerical analysis at S2 level.

## Aquinas Article Policy

Teaching chapters use a question, objections, contrary principle, main answer, and replies. Notation tables and appendices may record accepted exceptions.

## Chapter DAG

```mermaid
flowchart LR
    C1[01-floating-point-arithmetic] --> C2[02-conditioning-and-stability]
    C2[02-conditioning-and-stability] --> C3[03-root-finding]
    C3[03-root-finding] --> C4[04-interpolation]
    C4[04-interpolation] --> C5[05-numerical-differentiation]
    C5[05-numerical-differentiation] --> C6[06-quadrature]
    C6[06-quadrature] --> C7[07-linear-systems]
    C7[07-linear-systems] --> C8[08-eigenvalue-computation]
    C8[08-eigenvalue-computation] --> C9[09-least-squares]
    C9[09-least-squares] --> C10[10-ordinary-differential-equations]
    C10[10-ordinary-differential-equations] --> C11[11-error-estimation]
    C11[11-error-estimation] --> C12[12-numerical-analysis-synthesis]
```
