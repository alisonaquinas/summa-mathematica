---
title: Matrix Algebra
status: tested
sources:
  - linear-algebra-repo-derived §3
kg_deps:
  def:matrix-sum:
    - def:linear-algebra-matrix-algebra
  def:matrix-product:
    - def:linear-algebra-matrix-algebra
  def:matrix-inverse:
    - def:identity-and-zero-matrices
    - def:matrix-product
  thm:matrix-algebra-laws:
    - def:matrix-sum
    - def:matrix-product
    - def:identity-and-zero-matrices
  thm:inverse-equation-test:
    - def:matrix-inverse
exports:
  - def:linear-algebra-matrix-algebra
  - thm:matrix-algebra-laws
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should one calculate with matrices without treating matrix algebra as
ordinary arithmetic in disguise?

## Learning Targets

- Record matrix sizes and use them to decide whether an operation is defined.
- Compute matrix sums, scalar multiples, matrix-vector products, and matrix
  products.
- Explain why the columns of $Ax$ control the linear combination represented by
  a matrix-vector product.
- Interpret matrix multiplication as composition of input-output rules.
- Use identity, zero, and inverse matrices with correct size restrictions.
- Detect algebra-law errors, especially illegal operations and unjustified
  commutation.

## Prerequisites

The chapter uses vectors, linear combinations, and systems of linear equations
from the previous chapters. It also assumes that a column vector is read as an
ordered list of coordinates. No determinant or eigenvalue language is needed.

## Objections

One objection says that matrix algebra should copy scalar algebra: if numbers
can be added, multiplied, canceled, and rearranged, then matrices should behave
the same way once their entries are known.

Another objection says that matrix multiplication is just a complicated table
rule. On this view, it is enough to memorize row-by-column products and postpone
any interpretation until later chapters.

## On The Contrary

Matrix operations are governed first by size and only then by entry
calculation. Even when two products are both defined, reversing their order can
change the result or make the product meaningless.

## Main Answer

> [!def] Matrix algebra {#def:linear-algebra-matrix-algebra}
> Matrix algebra is the size-controlled arithmetic of rectangular arrays whose
> entries lie in a fixed number system. An $m \times n$ matrix has $m$ rows and
> $n$ columns. Its operations are defined only when the participating sizes fit
> the rule for the operation.

A matrix carries two kinds of information at once. Its entries are visible
numbers, but its size tells what kind of object the matrix can act on and what
kind of object it can produce. An $m \times n$ matrix can multiply a vector in
$\mathbb{R}^n$ and produce a vector in $\mathbb{R}^m$. The same array cannot be
used as though the row and column counts were interchangeable.

The first line of any matrix calculation should therefore be a size line. For
example,

$$
A \in \mathbb{R}^{3 \times 2}, \quad
B \in \mathbb{R}^{2 \times 4}, \quad
x \in \mathbb{R}^{2}
$$

tells us immediately that $Ax$ and $AB$ are defined, while $BA$ and $Bx$ are
not defined. This is not bookkeeping after the fact; it is part of the
mathematics.

> [!def] Matrix sum and scalar multiple {#def:matrix-sum}
> Matrices of the same size are added entry by entry. If $A=(a_{ij})$ and
> $B=(b_{ij})$ are both $m \times n$, then
> $A+B=(a_{ij}+b_{ij})$. For a scalar $c$, the scalar multiple
> $cA=(ca_{ij})$ has the same size as $A$.

The same-size condition is strict. A $2 \times 3$ matrix and a $3 \times 2$
matrix may have the same number of entries, but they cannot be added because
their corresponding positions do not match.

> [!example] Checking sizes before adding {#ex:matrix-addition-size-check}
> **Problem.** Let
> $A=\begin{bmatrix}2&-1&4\\0&5&3\end{bmatrix}$,
> $B=\begin{bmatrix}7&6&-2\\1&-4&8\end{bmatrix}$, and
> $C=\begin{bmatrix}3&9\\-1&0\\5&2\end{bmatrix}$. Compute $2A-B$ and decide
> whether $A+C$ is defined.
> **Setup.** Both $A$ and $B$ are $2 \times 3$, so $2A-B$ is defined. The
> matrix $C$ is $3 \times 2$, so $A+C$ is not defined.
> **Steps.**
> 1. Double each entry of $A$.
> 2. Subtract the corresponding entry of $B$.
> 3. Compare the sizes of $A$ and $C$ before attempting addition.
> **Answer.** Since
> $2A=\begin{bmatrix}4&-2&8\\0&10&6\end{bmatrix}$,
> $2A-B=\begin{bmatrix}-3&-8&10\\-1&14&-2\end{bmatrix}$. The sum $A+C$ is not
> defined.
> **Check.** Every subtraction in $2A-B$ used matching positions in two
> $2 \times 3$ matrices. The proposed sum $A+C$ fails before entries are
> considered because $2 \times 3 \ne 3 \times 2$.

### Matrix-Vector Products

Let $A$ be an $m \times n$ matrix with columns $a_1,\ldots,a_n$. For
$x=(x_1,\ldots,x_n)^T$, the product $Ax$ is

$$
Ax=x_1a_1+x_2a_2+\cdots+x_na_n.
$$

This column view is often clearer than the entry formula. The input vector does
not merely sit next to the matrix. Its coordinates choose a linear combination
of the columns of $A$.

> [!example] Columns of a matrix-vector product {#ex:columns-of-ax}
> **Problem.** Let
> $A=\begin{bmatrix}1&4&-2\\3&0&5\end{bmatrix}$ and
> $x=\begin{bmatrix}2\\-1\\3\end{bmatrix}$. Compute $Ax$ by columns.
> **Setup.** The columns of $A$ are
> $a_1=\begin{bmatrix}1\\3\end{bmatrix}$,
> $a_2=\begin{bmatrix}4\\0\end{bmatrix}$, and
> $a_3=\begin{bmatrix}-2\\5\end{bmatrix}$. The vector $x$ supplies weights
> $2,-1,3$.
> **Steps.**
> 1. Form $2a_1$.
> 2. Form $-a_2$.
> 3. Form $3a_3$.
> 4. Add the three resulting column vectors.
> **Answer.**
> $Ax=2\begin{bmatrix}1\\3\end{bmatrix}
> -\begin{bmatrix}4\\0\end{bmatrix}
> +3\begin{bmatrix}-2\\5\end{bmatrix}
> =\begin{bmatrix}-8\\21\end{bmatrix}$.
> **Check.** The input has three coordinates because $A$ has three columns, and
> the output has two coordinates because $A$ has two rows.

The equation $Ax=b$ therefore asks whether $b$ is a linear combination of the
columns of $A$. This is the bridge from systems of equations to matrix
notation: matrix algebra compresses the system, but it does not change the
question.

### Matrix Multiplication

> [!def] Matrix product {#def:matrix-product}
> If $A$ is $m \times n$ and $B$ is $n \times p$, then $AB$ is the
> $m \times p$ matrix whose $j$th column is $A$ times the $j$th column of
> $B$. Equivalently,
> $(AB)_{ij}=\sum_{k=1}^{n}a_{ik}b_{kj}$.

The inner sizes must match. The outside sizes become the size of the product:

$$
(m \times n)(n \times p)=m \times p.
$$

This rule explains the row-by-column formula, but it also explains why matrix
multiplication represents composition. If $B$ first sends an input in
$\mathbb{R}^p$ to an intermediate vector in $\mathbb{R}^n$, and $A$ then sends
that intermediate vector to $\mathbb{R}^m$, the combined rule is $AB$.

```mermaid
flowchart LR
    X["input x in R^p"] -->|"B"| Y["intermediate Bx in R^n"]
    Y -->|"A"| Z["output A(Bx) in R^m"]
    X -. "AB" .-> Z
```

The notation reads right to left as an action on vectors: $ABx=A(Bx)$.

> [!example] Multiplication as composition {#ex:matrix-composition-product}
> **Problem.** Let
> $A=\begin{bmatrix}2&1\\-3&4\end{bmatrix}$ and
> $B=\begin{bmatrix}0&5&1\\2&-1&3\end{bmatrix}$. Compute $AB$ and interpret
> its size.
> **Setup.** The product is defined because $A$ is $2 \times 2$ and $B$ is
> $2 \times 3$. The result must be $2 \times 3$.
> **Steps.**
> 1. Multiply $A$ by the first column of $B$.
> 2. Multiply $A$ by the second column of $B$.
> 3. Multiply $A$ by the third column of $B$.
> **Answer.**
> $AB=\begin{bmatrix}2&1\\-3&4\end{bmatrix}
> \begin{bmatrix}0&5&1\\2&-1&3\end{bmatrix}
> =\begin{bmatrix}2&9&5\\8&-19&9\end{bmatrix}$.
> It sends vectors in $\mathbb{R}^3$ to vectors in $\mathbb{R}^2$.
> **Check.** Each column of the answer is $A$ applied to the matching column of
> $B$, so the computed matrix represents the composite action $x \mapsto A(Bx)$.

### Identity, Zero, and Inverse Matrices

> [!def] Identity and zero matrices {#def:identity-and-zero-matrices}
> The identity matrix $I_n$ is the $n \times n$ matrix satisfying
> $I_nx=x$ for every $x \in \mathbb{R}^n$. A zero matrix has every entry equal
> to $0$; its size is written when ambiguity matters, such as $0_{m \times n}$.

Identity matrices do not have one universal size. If $A$ is $m \times n$, then
$I_mA=A$ and $AI_n=A$. Writing just $IA=A$ may hide the fact that the identity
on the left and the identity on the right have different sizes.

> [!def] Invertible matrix {#def:matrix-inverse}
> A square matrix $A$ is invertible when there is a square matrix $A^{-1}$ of
> the same size such that $A^{-1}A=I$ and $AA^{-1}=I$.

An inverse reverses the action of a square matrix. If $Ax=b$ and $A$ is
invertible, then multiplying on the left by $A^{-1}$ gives

$$
x=A^{-1}b.
$$

The side matters. Multiplying $Ax=b$ on the right by $A^{-1}$ is not a defined
operation because $b$ is a column vector.

> [!example] Using an inverse in the correct order {#ex:inverse-solves-system}
> **Problem.** Suppose
> $A=\begin{bmatrix}3&1\\2&1\end{bmatrix}$ and
> $A^{-1}=\begin{bmatrix}1&-1\\-2&3\end{bmatrix}$. Solve
> $Ax=\begin{bmatrix}7\\5\end{bmatrix}$.
> **Setup.** Since $A$ is invertible, multiply the equation on the left by
> $A^{-1}$.
> **Steps.**
> 1. Compute $x=A^{-1}b$.
> 2. Substitute the result into $Ax$.
> 3. Verify that the original right-hand side returns.
> **Answer.**
> $x=\begin{bmatrix}1&-1\\-2&3\end{bmatrix}
> \begin{bmatrix}7\\5\end{bmatrix}
> =\begin{bmatrix}2\\1\end{bmatrix}$.
> **Check.**
> $\begin{bmatrix}3&1\\2&1\end{bmatrix}
> \begin{bmatrix}2\\1\end{bmatrix}
> =\begin{bmatrix}7\\5\end{bmatrix}$, so the solution satisfies the original
> system.

### Algebraic Laws and Their Limits

> [!thm] Matrix algebra laws {#thm:matrix-algebra-laws}
> Whenever all displayed sums and products are defined, matrices obey
> associativity of addition and multiplication, distributive laws, additive
> identities and inverses, and compatible scalar multiplication. They do not
> obey a general commutative law for multiplication.
> [!proof]
> Entrywise addition and scalar multiplication inherit their laws from the
> underlying number system at each position. For multiplication, the $j$th
> column of $(AB)C$ and the $j$th column of $A(BC)$ are both obtained by first
> forming the same linear combination prescribed by $C$ and then applying $B$
> and $A$ in order. Thus multiplication is associative when sizes allow it.
> Distributive laws follow because applying a matrix to a sum of columns applies
> to each column and then adds the results. No step proves commutativity; a
> counterexample shows that such a law is false.

The phrase "whenever defined" is essential. The formal law

$$
A(B+C)=AB+AC
$$

requires $B$ and $C$ to have the same size and requires $A$ to be conformable
with both. A symbolic expression can look familiar and still be meaningless.

> [!example] Noncommuting products {#ex:matrix-noncommutativity}
> **Problem.** Let
> $P=\begin{bmatrix}1&2\\0&1\end{bmatrix}$ and
> $Q=\begin{bmatrix}3&0\\4&-1\end{bmatrix}$. Compute $PQ$ and $QP$.
> **Setup.** Both products are defined because both matrices are $2 \times 2$.
> **Steps.**
> 1. Compute the first product in the order $P$ then $Q$ as written, $PQ$.
> 2. Compute the reversed product $QP$.
> 3. Compare corresponding entries.
> **Answer.**
> $PQ=\begin{bmatrix}11&-2\\4&-1\end{bmatrix}$, while
> $QP=\begin{bmatrix}3&6\\4&7\end{bmatrix}$. Therefore $PQ \ne QP$.
> **Check.** The upper-left entries already differ: $11 \ne 3$. This is a
> valid counterexample to the general claim that matrix multiplication
> commutes.

> [!thm] Inverse equation test {#thm:inverse-equation-test}
> If $A$ is invertible, then the equation $Ax=b$ has the unique solution
> $x=A^{-1}b$.
> [!proof]
> Multiplying $Ax=b$ on the left by $A^{-1}$ gives
> $A^{-1}Ax=A^{-1}b$, hence $Ix=A^{-1}b$ and $x=A^{-1}b$. Conversely, substituting
> $x=A^{-1}b$ gives $A(A^{-1}b)=(AA^{-1})b=Ib=b$. If $y$ were another solution,
> then $Ay=b$ and the same left multiplication gives $y=A^{-1}b$, so the
> solution is unique.

## Common Failure Modes

- Adding matrices with different shapes because they have the same number of
  entries.
- Treating $AB$ and $BA$ as interchangeable.
- Canceling a matrix from one side of an equation without knowing it is
  invertible.
- Using an identity matrix without checking whether the left or right identity
  has the needed size.
- Computing an entry formula while forgetting what kind of vector the product
  can accept and produce.

## Practice Directions

When practicing, write the size of every matrix over the first line of work.
Then name the operation, check that it is defined, compute, and verify by the
meaning of the product. For matrix-vector products, verify by columns. For
matrix products, verify by composition. For inverse use, verify by substitution
into the original equation.

## Replies

To the first objection: matrix algebra shares some scalar laws, but only under
size restrictions, and matrix multiplication is not generally commutative. The
valid laws are therefore not copied blindly from scalar arithmetic; they are
re-earned from the definitions.

To the second objection: the row-by-column rule is useful, but it is not the
whole subject. The column and composition interpretations explain why the rule
has the shape it does and prevent many common errors.
