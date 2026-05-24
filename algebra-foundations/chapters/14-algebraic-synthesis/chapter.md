---
title: Algebraic Synthesis
status: tested
sources:
  - algebra-foundations-repo-derived section 14
kg_deps:
  def:algebra-foundations-algebraic-synthesis:
    - def:algebraic-expression-foundation
    - def:equivalent-equation-move
    - def:equivalent-inequality-move
    - def:algebra-foundations-function
    - def:polynomial-standard-form
    - def:rational-expression-domain
    - def:principal-root
    - def:exponential-function
    - def:logarithm-domain
    - def:system-solution
  def:algebraic-routing-decision:
    - def:algebra-foundations-algebraic-synthesis
  def:solution-set-invariant:
    - def:equivalent-equation-move
    - def:equivalent-inequality-move
    - def:rational-expression-domain
  def:cumulative-verification-test:
    - def:solution-set-invariant
  thm:method-selection-principle:
    - def:algebraic-routing-decision
    - def:solution-set-invariant
  thm:cumulative-check-principle:
    - def:cumulative-verification-test
  thm:algebra-foundations-algebraic-synthesis-test:
    - thm:method-selection-principle
    - thm:cumulative-check-principle
exports:
  - def:algebra-foundations-algebraic-synthesis
  - def:algebraic-routing-decision
  - def:solution-set-invariant
  - def:cumulative-verification-test
  - thm:method-selection-principle
  - thm:cumulative-check-principle
  - thm:algebra-foundations-algebraic-synthesis-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner choose an algebra method when a problem mixes expressions, equations, inequalities, functions, models, polynomials, rational and radical forms, exponential and logarithmic forms, systems, and sequences?

## Learning Targets

- Route a problem by object type before choosing a procedure.
- Distinguish value-preserving expression rewrites from solution-set-preserving equation and inequality moves.
- Match common algebra forms to reliable methods: factoring, clearing denominators, sign charts, graph features, inverse operations, substitution, elimination, and sequence formulas.
- Explain why two similar-looking symbols can require different methods because they ask different questions.
- Check final answers against original restrictions, original equations, original inequalities, original data, or original sequence conditions.
- Diagnose cumulative errors such as illegal cancellation, lost domain restrictions, unsupported model choice, and accepting extraneous candidates.

## Prerequisites

This chapter uses the whole Algebra Foundations course. The immediate references are the expression rewrite test, equivalent equation moves, inequality solution sets, function domain and graph language, linear and exponential models, quadratic and polynomial factoring, rational-expression restrictions, radical and logarithmic domain checks, systems as common-solution problems, and sequence formulas.

## Objections

One objection says that a final chapter should only summarize earlier chapters, since each method has already been taught.

Another objection says that mixed review problems are unfair because the student cannot know in advance which chapter technique is intended.

## On The Contrary

Algebraic skill is shown when the learner can identify the object, preserve the right invariant, and choose the method for that object before calculation begins.

## Main Answer

> [!def] Algebraic Synthesis {#def:algebra-foundations-algebraic-synthesis}
> Algebraic synthesis is the practice of choosing and coordinating algebra methods across topics by naming the object, preserving the correct invariant, and verifying the result against the original task.

> [!def] Algebraic Routing Decision {#def:algebraic-routing-decision}
> An algebraic routing decision is the choice of method made after asking what kind of object is present: expression, equation, inequality, function, model, polynomial, rational expression, radical expression, logarithmic expression, system, or sequence.

> [!def] Solution Set Invariant {#def:solution-set-invariant}
> A solution set invariant is the set of values that must remain unchanged while solving an equation, inequality, system, or model condition. Expression simplification preserves value on a domain; solving preserves the values that satisfy a condition.

The first question is not "Which formula do I remember?" It is "What kind of answer is being requested?" A simplified expression, a solution set, an interval, a graph feature, a model formula, an ordered pair, and a sequence rule are different objects. They permit different moves and require different checks.

| Object in the task | Better first question | Common method | Final check |
|---|---|---|---|
| Expression | What domain or restrictions belong to the original form? | Factor, combine like terms, use exponent or radical laws. | Same value on the original domain. |
| Equation | What values make the statement true? | Reversible equation moves, factoring, inverse operations. | Substitute candidates in the original equation. |
| Inequality | Where is the expression positive, negative, or zero? | Equivalent inequality moves, sign chart, interval notation. | Test intervals and endpoints in the original inequality. |
| Function | What is input, output, domain, range, or graph behavior? | Evaluate, transform, compose, find intercepts or asymptotes. | Check features against the function definition. |
| Model | What relationship does the data support? | Linear rate, exponential ratio, quadratic shape, or stated formula. | Verify parameters against given data and units. |
| Polynomial | Are factors, zeros, degree, or end behavior needed? | Factor, divide, use zeros and multiplicity. | Connect algebraic factors to requested feature. |
| Rational form | Which denominators cannot be zero? | Factor, cancel factors, use LCD, clear denominators conditionally. | Keep original restrictions and check candidates. |
| Radical form | Which roots and signs are defined? | Isolate radicals, square with caution, use principal roots. | Reject candidates failing the original radical equation. |
| Exponential form | Is change multiplicative over equal steps? | Identify base, growth/decay factor, or continuous rate. | Check initial value, unit, and data fit. |
| Logarithmic form | Are all arguments positive? | Convert to exponential form, use log laws only legally. | Check positive arguments in the original equation. |
| System | What values satisfy all conditions together? | Substitution, elimination, graph intersection, matrix bookkeeping. | Check every original equation or constraint. |
| Sequence or series | Is the rule recursive, explicit, arithmetic, geometric, or summed? | Compare differences or ratios, solve for parameters. | Check indexed terms and units. |

### Routing Before Calculation

> [!thm] Method Selection Principle {#thm:method-selection-principle}
> A method is justified only after the task object and invariant are known. The same visible algebraic form may require different work when it is used as an expression, equation, inequality, function, model, system constraint, or sequence rule.
> [!proof]
> An expression rewrite must preserve value on a domain. An equation move must preserve the solution set. An inequality move must preserve order and may require sign reversal or interval testing. A model must preserve the data relation and units. A system must preserve simultaneous truth. Since these invariants differ, method choice cannot be justified by visual pattern alone.

The route can be made explicit.

1. Name the requested answer type.
2. Record restrictions before simplifying, clearing denominators, taking roots, or using logarithms.
3. Choose the method that preserves the relevant invariant.
4. Carry the calculation out in a form that keeps restrictions visible.
5. Verify in the original problem, not only in the transformed form.

> [!example] Same form different object {#ex:same-form-different-object}
> **Problem.** Simplify \((x^2-9)/(x^2-3x)\), then solve \((x^2-9)/(x^2-3x)=0\).
> **Setup.** The first task asks for an equivalent expression on its domain; the second asks for a solution set.
> **Steps.**
> 1. Factor the original denominator \(x^2-3x=x(x-3)\), so \(x \ne 0\) and \(x \ne 3\).
> 2. Factor the numerator: \(x^2-9=(x-3)(x+3)\).
> 3. For simplification, cancel the common factor to get \((x+3)/x\) while keeping \(x \ne 0,3\).
> 4. For the equation, set the original numerator equal to zero and keep the original restrictions.
> 5. The numerator gives \(x=3\) or \(x=-3\), but \(x=3\) is excluded by the original denominator.
> **Answer.** The simplified expression is \((x+3)/x\), with \(x \ne 0,3\). The equation solution is \(x=-3\).
> **Check.** At \(x=-3\), the original fraction has numerator \(0\) and nonzero denominator; at \(x=3\), the original fraction is undefined.

This example uses a rational expression, a polynomial factorization, and an equation. The calculation changes because the requested answer changes.

### Inequalities, Domains, And Intervals

Inequalities need more than equation solving. Multiplying by an unknown sign can reverse order, and rational or factored forms can change sign at zeros and undefined points. A sign chart records intervals where the original inequality is true.

> [!example] Inequality routing with restrictions {#ex:inequality-routing-with-restrictions}
> **Problem.** Solve \((x-1)(x+2)/(x-3) \ge 0\).
> **Setup.** This is an inequality with a rational expression, so zeros and undefined points split the number line.
> **Steps.**
> 1. The critical numbers are \(-2\) and \(1\) from numerator zeros and \(3\) from the denominator.
> 2. Test intervals \((-\infty,-2)\), \((-2,1)\), \((1,3)\), and \((3,\infty)\).
> 3. The signs are negative, positive, negative, and positive respectively.
> 4. Include \(-2\) and \(1\) because they make the numerator zero and the denominator nonzero.
> 5. Exclude \(3\) because it makes the original denominator zero.
> **Answer.** The solution set is \([-2,1]\cup(3,\infty)\).
> **Check.** Testing \(x=0\) gives \(2/(-3)<0\), so the interval \((-2,1)\) would be wrong if signs were not computed from the original expression; testing \(x=4\) gives a positive value.

### Functions, Models, And Data

A formula can be a function rule, a model, or an equation to solve. Model selection requires evidence from data. Constant differences suggest a linear route; constant ratios suggest an exponential route. Neither route is justified by growth alone.

> [!example] Choose linear or exponential model {#ex:choose-linear-or-exponential-model}
> **Problem.** A table gives \(t=0,1,2\) and \(A=100,115,132.25\). Choose a simple model type and write the model.
> **Setup.** Model choice depends on how outputs change over equal input steps.
> **Steps.**
> 1. Compute differences: \(115-100=15\) and \(132.25-115=17.25\), not constant.
> 2. Compute ratios: \(115/100=1.15\) and \(132.25/115=1.15\), constant.
> 3. Choose an exponential model \(A(t)=A_0b^t\).
> 4. Use \(A_0=100\) and \(b=1.15\).
> **Answer.** \(A(t)=100(1.15)^t\), meaning \(15\%\) growth per time step.
> **Check.** The model gives \(A(0)=100\), \(A(1)=115\), and \(A(2)=132.25\).

This route uses functions and exponential models. If the same table were a finite sequence instead of a model, the same ratio would support a geometric sequence rule for the listed index set. The verification still returns to the original data.

### Inverse Operations Across Radical And Logarithmic Forms

Radical and logarithmic equations often look like inverse-operation drills. The synthesis issue is the order of restrictions. Log arguments must be positive, even roots require nonnegative radicands, and squaring can introduce candidates.

> [!example] Log radical routing {#ex:log-radical-routing}
> **Problem.** Solve \(\log_2(\sqrt{x+7})=2\).
> **Setup.** The logarithm requires \(\sqrt{x+7}>0\), and the square root requires \(x+7 \ge 0\).
> **Steps.**
> 1. Convert the logarithmic equation to exponential form: \(\sqrt{x+7}=2^2\).
> 2. Square both sides to get \(x+7=16\).
> 3. Solve \(x=9\).
> 4. Check the original argument and equation.
> **Answer.** \(x=9\).
> **Check.** \(\sqrt{9+7}=4>0\), and \(\log_2(4)=2\).

The route is not merely "take logs" or "square both sides." It is: establish the domain, convert the logarithm, square a positive equality, then check the original statement.

### Systems And Sequences

Some cumulative problems combine a sequence rule with a system. The system method determines parameters; the sequence meaning explains what those parameters represent.

> [!example] Sequence parameters from a system {#ex:sequence-system-routing}
> **Problem.** An arithmetic sequence has \(a_4=17\) and \(a_9=42\). Find an explicit formula for \(a_n\).
> **Setup.** Use \(a_n=a_1+(n-1)d\), then solve the two conditions as a system for \(a_1\) and \(d\).
> **Steps.**
> 1. From \(a_4=17\), write \(a_1+3d=17\).
> 2. From \(a_9=42\), write \(a_1+8d=42\).
> 3. Subtract the first equation from the second to get \(5d=25\), so \(d=5\).
> 4. Substitute into \(a_1+3d=17\) to get \(a_1=2\).
> 5. Write \(a_n=2+5(n-1)\), or \(a_n=5n-3\).
> **Answer.** \(a_n=5n-3\).
> **Check.** \(a_4=20-3=17\) and \(a_9=45-3=42\).

### Cumulative Verification

> [!def] Cumulative Verification Test {#def:cumulative-verification-test}
> A cumulative verification test is the final check matched to the original task: domain check for expressions, substitution for equations, interval testing for inequalities, data fit for models, graph-feature consistency for functions, every-equation checking for systems, and index checking for sequences.

> [!thm] Cumulative Check Principle {#thm:cumulative-check-principle}
> In a mixed algebra problem, the last check must be performed in the original representation that stated the problem, not merely in the simplified, squared, condensed, cleared, or modeled representation.
> [!proof]
> Transformations can hide restrictions, add candidates, drop intervals, or change the represented object. Clearing denominators hides denominator zeros. Squaring may add extraneous roots. Condensing logarithms can hide argument conditions. Fitting a model can ignore units or data type. Checking in the original representation detects these changes because the original representation contains the task's actual conditions.

> [!thm] Algebraic Synthesis Test {#thm:algebra-foundations-algebraic-synthesis-test}
> Algebraic synthesis work is complete when it states the requested answer type, records original restrictions, selects a method that preserves the proper invariant, carries out the method with restrictions visible, and verifies the result in the original task.
> [!proof]
> The answer type determines whether the work should preserve value, solution set, order relation, function behavior, data fit, simultaneous truth, or indexed terms. Restrictions define the original object. The method is valid only when it preserves that object's invariant. Keeping restrictions visible prevents hidden domain changes. Original-task verification confirms that the final answer solves the problem that was asked.

## Mixed Problem Checklist

Use this checklist before starting a cumulative problem.

| If the prompt says | Route first to | Avoid |
|---|---|---|
| "Simplify" | expression and domain | solving for \(x\) when no equation exists |
| "Solve" | equation, inequality, or system solution set | reporting only a simplified form |
| "Graph" or "describe" | function features | ignoring domain, intercepts, asymptotes, or transformations |
| "Model" or "predict" | data relation and units | choosing exponential from increase alone |
| "Find all values" | restrictions plus candidate generation | accepting candidates from a transformed equation only |
| "Find a formula for \(a_n\)" | sequence type and index meaning | treating \(n\) as an ordinary continuous variable without context |

## Common Failure Modes

- Simplifying a rational expression and forgetting excluded values from the original denominator.
- Solving a simplified equation and accepting a value where the original expression is undefined.
- Treating an inequality like an equation and skipping interval signs.
- Using a logarithm law before checking positive arguments.
- Replacing \(\sqrt{u^2}\) by \(u\) when the principal root requires \(|u|\).
- Calling data exponential because it increases, without checking ratios.
- Reporting one coordinate from a system instead of an ordered pair or tuple.
- Finding a sequence parameter but not checking the requested indexed terms.

## Practice Directions

- Before calculating, write one sentence: "The requested answer is..."
- Record restrictions on a separate line and keep them until the final answer.
- For each move, say which invariant is preserved: value, solution set, order relation, data fit, or simultaneous truth.
- Check the answer in the original statement, especially after clearing denominators, squaring, condensing logarithms, or fitting a model.
- When a problem mixes topics, use the most restrictive check among the topics involved.

## Replies

To the first objection: a summary lists topics, but synthesis teaches the routing decision between topics. The chapter's value lies in showing why the same algebraic form can demand different work depending on the requested answer.

To the second objection: mixed review is fair when the method is not guessed from a chapter label. The learner routes from object, invariant, and verification. Those features are present in the problem statement itself.
