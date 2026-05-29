---
title: Logarithmic Models
status: tested
sources:
  - algebra-foundations-repo-derived ch.11
kg_deps:
  def:logarithm-as-inverse:
    - def:algebra-foundations-logarithmic-models
  def:logarithm-domain:
    - def:logarithm-as-inverse
  def:common-natural-log:
    - def:logarithm-as-inverse
  def:logarithmic-modeling-workflow:
    - def:logarithm-as-inverse
    - def:algebra-foundations-exponential-models
  thm:logarithm-laws:
    - def:logarithm-domain
  thm:change-of-base:
    - def:logarithm-as-inverse
  thm:log-equation-check:
    - def:logarithm-domain
  thm:algebra-foundations-logarithmic-models-test:
    - thm:logarithm-laws
    - thm:change-of-base
    - thm:log-equation-check
exports:
  - def:algebra-foundations-logarithmic-models
  - def:logarithm-as-inverse
  - def:logarithm-domain
  - def:common-natural-log
  - def:logarithmic-modeling-workflow
  - thm:logarithm-laws
  - thm:change-of-base
  - thm:log-equation-check
  - thm:algebra-foundations-logarithmic-models-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use logarithms as inverse exponential tools without losing the domain conditions that make the work true?

## Learning Targets

- Convert correctly between logarithmic form and exponential form.
- Interpret common logarithms and natural logarithms as particular bases.
- State the domain of a logarithmic expression and identify the vertical asymptote of a transformed logarithmic graph.
- Expand and condense logarithmic expressions only when all log arguments are positive.
- Use change of base to evaluate or compare logarithms.
- Solve logarithmic equations by checking positive arguments in the original equation.
- Use logarithms to solve exponential time-to-threshold models and interpret logarithmic scales.
- Reject extraneous candidates produced by condensing or exponentiating.

## Prerequisites

This chapter uses function notation, inverse functions, exponent rules, equation checking, and domain restrictions from earlier chapters. The base \(b\) of a real logarithm must satisfy \(b>0\) and \(b \ne 1\).

## Objections

One objection says that logarithms are just calculator buttons, so algebraic form and graph information are secondary.

Another objection says that log laws look like exponent laws in reverse, so they can be applied first and checked later.

## On The Contrary

A logarithm is an inverse exponential statement. Its argument must be positive before any law, graph reading, or equation-solving step is legitimate.

## Main Answer

> [!def] Logarithmic Models {#def:algebra-foundations-logarithmic-models}
> This chapter studies expressions, equations, and functions built from logarithms. A logarithmic model records an exponent needed to produce a positive quantity from a fixed positive base not equal to \(1\).

> [!def] Logarithm As Exponential Inverse {#def:logarithm-as-inverse}
> For \(b>0\) and \(b \ne 1\), the statement \(\log_b(y)=x\) means exactly \(b^x=y\). Thus \(\log_b\) is the inverse of the exponential function \(x \mapsto b^x\) on positive outputs.

The conversion is not optional notation. It is the meaning of a logarithm.

| Logarithmic form | Exponential form | Meaning |
|---|---|---|
| \(\log_2(8)=3\) | \(2^3=8\) | The exponent on \(2\) is \(3\). |
| \(\log_5(1/25)=-2\) | \(5^{-2}=1/25\) | Negative exponents produce reciprocals. |
| \(\log_b(y)=x\) | \(b^x=y\) | The argument \(y\) is positive. |

> [!example] Convert between forms {#ex:exponential-logarithmic-conversion}
> **Problem.** Convert \(\log_3(81)=4\) to exponential form, and convert \(10^{-2}=0.01\) to logarithmic form.
> **Setup.** A logarithm names the exponent on its base.
> **Steps.**
> 1. In \(\log_3(81)=4\), the base is \(3\), the exponent is \(4\), and the positive output is \(81\).
> 2. Therefore the exponential form is \(3^4=81\).
> 3. In \(10^{-2}=0.01\), the base is \(10\), the exponent is \(-2\), and the positive output is \(0.01\).
> 4. Therefore the logarithmic form is \(\log_{10}(0.01)=-2\).
> **Answer.** \(3^4=81\) and \(\log_{10}(0.01)=-2\).
> **Check.** Both arguments, \(81\) and \(0.01\), are positive.

### Domain And Graphs

> [!def] Logarithm Domain {#def:logarithm-domain}
> The domain of \(\log_b(g(x))\) is the set of all \(x\) for which \(g(x)>0\). A transformed graph \(y=a\log_b(x-h)+k\) has vertical asymptote \(x=h\) and domain \(x>h\).

Because exponential outputs are positive, logarithmic inputs must be positive. For \(y=\log_b(x)\), the point \((1,0)\) appears because \(b^0=1\), and the point \((b,1)\) appears because \(b^1=b\). The graph is the reflection of \(y=b^x\) across the line \(y=x\), because inverse functions swap input and output.

> [!example] Domain and asymptote {#ex:log-domain-asymptote}
> **Problem.** State the domain and vertical asymptote of \(f(x)=\log_2(x-3)+5\), and name two graph points.
> **Setup.** The log argument must be positive: \(x-3>0\).
> **Steps.**
> 1. Solve \(x-3>0\) to get \(x>3\).
> 2. The boundary \(x=3\) is the vertical asymptote.
> 3. Use \(x-3=1\) to get \(x=4\), so \(f(4)=\log_2(1)+5=5\).
> 4. Use \(x-3=2\) to get \(x=5\), so \(f(5)=\log_2(2)+5=6\).
> **Answer.** Domain \(x>3\), vertical asymptote \(x=3\), and points \((4,5)\) and \((5,6)\).
> **Check.** Both chosen inputs make the argument \(x-3\) positive.

> [!def] Common And Natural Logarithms {#def:common-natural-log}
> The common logarithm \(\log(x)\) means \(\log_{10}(x)\). The natural logarithm \(\ln(x)\) means \(\log_e(x)\), where \(e\) is the natural exponential base. Both require \(x>0\).

### Logarithm Laws

> [!thm] Logarithm Laws {#thm:logarithm-laws}
> For \(b>0\), \(b \ne 1\), and positive \(M,N\), the laws are \(\log_b(MN)=\log_b(M)+\log_b(N)\), \(\log_b(M/N)=\log_b(M)-\log_b(N)\), and \(\log_b(M^r)=r\log_b(M)\) for exponents \(r\) allowed in the real-valued expression.
> [!proof]
> If \(\log_b(M)=u\) and \(\log_b(N)=v\), then \(b^u=M\) and \(b^v=N\). Exponent laws give \(MN=b^{u+v}\) and \(M/N=b^{u-v}\), so the corresponding logarithms are \(u+v\) and \(u-v\). The power law follows from \((b^u)^r=b^{ru}\) where both sides are defined. Each step uses positive log arguments.

The laws combine products, quotients, and powers. They do not turn sums inside a logarithm into sums outside it: \(\log_b(M+N)\) is not \(\log_b(M)+\log_b(N)\).

> [!example] Expand and condense legally {#ex:expand-condense-log}
> **Problem.** Expand \(\log_4(16x^3/y)\), and then condense \(2\log_4(x)-\log_4(y)\). State restrictions.
> **Setup.** Each log argument must be positive, so \(x>0\) and \(y>0\) for these rewrites.
> **Steps.**
> 1. Use the quotient law: \(\log_4(16x^3/y)=\log_4(16x^3)-\log_4(y)\).
> 2. Use the product law: \(\log_4(16x^3)=\log_4(16)+\log_4(x^3)\).
> 3. Use the power law: \(\log_4(16)+\log_4(x^3)-\log_4(y)=2+3\log_4(x)-\log_4(y)\).
> 4. Condense \(2\log_4(x)-\log_4(y)\) as \(\log_4(x^2)-\log_4(y)=\log_4(x^2/y)\).
> **Answer.** The expansion is \(2+3\log_4(x)-\log_4(y)\); the condensed form is \(\log_4(x^2/y)\), with \(x>0\) and \(y>0\).
> **Check.** No law was applied to a sum inside a logarithm, and every displayed logarithm has a positive argument under the stated restrictions.

### Change Of Base

> [!thm] Change Of Base {#thm:change-of-base}
> For \(b>0\), \(b \ne 1\), \(a>0\), \(a \ne 1\), and \(M>0\), \(\log_b(M)=\log_a(M)/\log_a(b)\).
> [!proof]
> Let \(x=\log_b(M)\). Then \(b^x=M\). Taking \(\log_a\) of both sides gives \(\log_a(b^x)=\log_a(M)\). The power law gives \(x\log_a(b)=\log_a(M)\), and \(\log_a(b) \ne 0\) because \(b \ne 1\). Therefore \(x=\log_a(M)/\log_a(b)\).

> [!example] Change of base evaluation {#ex:change-of-base-evaluation}
> **Problem.** Evaluate \(\log_4(32)\) using base \(2\).
> **Setup.** Change of base gives \(\log_4(32)=\log_2(32)/\log_2(4)\).
> **Steps.**
> 1. Compute \(\log_2(32)=5\) because \(2^5=32\).
> 2. Compute \(\log_2(4)=2\) because \(2^2=4\).
> 3. Divide to get \(\log_4(32)=5/2\).
> **Answer.** \(\log_4(32)=5/2\).
> **Check.** \(4^{5/2}=(2^2)^{5/2}=2^5=32\).

### Logarithmic Equations

> [!thm] Logarithmic Equation Check {#thm:log-equation-check}
> A solution of a logarithmic equation is valid only if every logarithm in the original equation has a positive argument at that value and the original equation is true after substitution.
> [!proof]
> Condensing logarithms and exponentiating can produce candidate equations whose algebraic roots include values outside the original logarithmic domain. Since logarithms are defined only for positive arguments, original-domain substitution is required before accepting any candidate.

> [!example] Log equation with extraneous candidate {#ex:log-equation-extraneous}
> **Problem.** Solve \(\log_2(x-1)+\log_2(x-3)=3\).
> **Setup.** The original arguments require \(x-1>0\) and \(x-3>0\), so \(x>3\).
> **Steps.**
> 1. Condense the left side: \(\log_2((x-1)(x-3))=3\).
> 2. Convert to exponential form: \((x-1)(x-3)=2^3=8\).
> 3. Expand and solve: \(x^2-4x+3=8\), so \(x^2-4x-5=0\).
> 4. Factor: \((x-5)(x+1)=0\), giving candidates \(x=5\) and \(x=-1\).
> 5. Check the original log arguments.
> **Answer.** \(x=5\).
> **Check.** \(x=5\) gives positive arguments \(4\) and \(2\), and \(\log_2(4)+\log_2(2)=2+1=3\). The candidate \(x=-1\) makes both original arguments negative, so it is extraneous.

### Applied Logarithmic Modeling

> [!def] Logarithmic modeling workflow {#def:logarithmic-modeling-workflow}
> A logarithmic modeling workflow uses logarithms to answer an inverse
> exponential question, read a multiplicative scale, or linearize positive
> multiplicative data. The workflow must identify the positive quantity being
> logged and state the unit meaning of the answer.

The most common algebra-foundations use is a time-to-threshold question. If a
model has the form \(A(t)=A_0b^t\), then solving \(A(t)=T\) asks for the
exponent \(t\). Divide by \(A_0\), then use logarithms:
\[
t=\frac{\log(T/A_0)}{\log b}.
\]
The base used for the logarithm does not matter as long as the same base is
used in numerator and denominator.

> [!example] Time to reach a threshold {#ex:logarithmic-time-threshold}
> **Problem.** A savings balance is modeled by \(A(t)=900(1.04)^t\), with
> \(t\) in years. Find when the balance first reaches \(1400\) dollars.
> **Setup.** This is an inverse exponential question: solve for the exponent
> \(t\).
> **Steps.**
> 1. Set the model equal to the threshold: \(900(1.04)^t=1400\).
> 2. Divide by \(900\): \((1.04)^t=1400/900\).
> 3. Take logarithms of both sides:
>    \(t\log(1.04)=\log(1400/900)\).
> 4. Divide: \(t=\log(1400/900)/\log(1.04)\approx 11.31\).
> **Answer.** The model reaches \(1400\) dollars after about \(11.31\) years,
> so a whole-year report would say during year \(12\).
> **Check.** The ratio \(1400/900\) is positive, so the logarithm is legal, and
> substituting \(t\approx 11.31\) gives approximately \(1400\).

> [!thm] Logarithmic Models Test {#thm:algebra-foundations-logarithmic-models-test}
> Work with logarithmic models is complete when it states the base restrictions, keeps every log argument positive, uses log laws only on products, quotients, and powers with legal arguments, connects graphs to inverse exponentials, and checks equation candidates in the original logarithmic equation.
> [!proof]
> Base restrictions make the logarithm an inverse of an exponential function. Positive arguments identify the domain and graph asymptotes. Log laws are consequences of exponent laws only on that domain. Original-equation checks remove candidates introduced by condensing or exponentiating.

## Common Failure Modes

- Taking \(\log_b(x)\) at \(x \le 0\).
- Treating \(\log_b(M+N)\) as \(\log_b(M)+\log_b(N)\).
- Condensing logs without first requiring each separate argument to be positive.
- Forgetting that a horizontal shift changes the vertical asymptote.
- Accepting every algebraic root of a condensed logarithmic equation.

## Practice Directions

- Convert each logarithmic statement to exponential form before solving if the meaning is unclear.
- Write argument inequalities before expanding, condensing, or graphing.
- For graphs of \(a\log_b(x-h)+k\), record the asymptote \(x=h\) and then transform known points.
- For logarithmic equations, solve for candidates and then substitute into the original equation, not only into the condensed equation.

## Replies

To the first objection: calculator evaluation is only one use of logarithms. Algebraic work requires knowing that a logarithm asks for an exponent and that its input must be positive.

To the second objection: log laws are justified by exponent laws, but only after their hypotheses are met. Checking later cannot repair a law that was applied to a nonpositive argument or to an unsupported sum.
