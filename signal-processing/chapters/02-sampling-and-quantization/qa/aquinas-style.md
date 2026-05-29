# Aquinas-Style Review - Sampling And Quantization

score: 16/20

## Question Form

The chapter now opens from the operational problem: Sampling maps `x_c(t)` to `x[n]=x_c(nT_s)`. The sampling theorem is a conditional reconstruction result, aliasing is a frequency ambiguity caused by sampling, and quantization is amplitude distortion caused by finite levels.

## Objections

The objections target vocabulary-only answers, formula use without hypotheses, and late repair of boundary cases.

## Contrary

A signal-processing method is valid only after the signal model, system model, units, and failure mode are explicit.

## Main Answer

The chapter teaches sampling theorem, aliasing, quantization through theorem tests, worked traces, edge cases, and practice with solutions in sidecars.

## Replies

Replies return to dependency, hypothesis control, and boundary behavior.

## Logical Flow

Flow is question, objections, contrary, main answer, load-bearing objects, theorem shelf, proof/design architecture, worked examples, edge cases, verification lab, practice, failure mode, replies.

## Voice

Voice is compressed but instructional. Claims tie to computations, design choices, or model checks.

## Term Control

Terms controlled here: sampling theorem, aliasing, quantization. Placeholder routing language was replaced with topic-specific teaching.

## Verification

- Use hertz and radians/sample consistently; check bandwidth before invoking reconstruction; check quantizer range before using `Delta^2/12` noise estimates.
- Worked examples and exercises are chapter-specific.
- Source prose was not copied.

## Source-Specific Judgment

Clean-room chapter aligned to `docs/signal-processing-source-notes.md` and local source-family boundaries.
