# Aquinas-Style Review - FIR And IIR Filter Design

score: 16/20

## Question Form

The chapter now opens from the operational problem: Filter design turns passband, stopband, ripple, attenuation, transition width, phase, delay, and implementation constraints into coefficients. FIR and IIR designs trade stability, phase, order, and cost.

## Objections

The objections target vocabulary-only answers, formula use without hypotheses, and late repair of boundary cases.

## Contrary

A signal-processing method is valid only after the signal model, system model, units, and failure mode are explicit.

## Main Answer

The chapter teaches FIR windows, IIR transforms, filter specs through theorem tests, worked traces, edge cases, and practice with solutions in sidecars.

## Replies

Replies return to dependency, hypothesis control, and boundary behavior.

## Logical Flow

Flow is question, objections, contrary, main answer, load-bearing objects, theorem shelf, proof/design architecture, worked examples, edge cases, verification lab, practice, failure mode, replies.

## Voice

Voice is compressed but instructional. Claims tie to computations, design choices, or model checks.

## Term Control

Terms controlled here: FIR windows, IIR transforms, filter specs. Placeholder routing language was replaced with topic-specific teaching.

## Verification

- Translate words into specs first; choose FIR for linear phase and guaranteed stability, IIR for sharp low-order magnitude response; verify response and pole locations.
- Worked examples and exercises are chapter-specific.
- Source prose was not copied.

## Source-Specific Judgment

Clean-room chapter aligned to `docs/signal-processing-source-notes.md` and local source-family boundaries.
