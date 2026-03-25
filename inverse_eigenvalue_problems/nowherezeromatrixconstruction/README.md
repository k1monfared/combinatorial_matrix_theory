# Nowhere-Zero Matrix Construction

## Overview

Given $n$ real numbers $\lambda_1, \lambda_2, \ldots, \lambda_n$ with at least two of them being distinct, this code constructs a **real symmetric matrix with no zero entries** whose eigenvalues are the given numbers.

## Mathematical Background

### The Problem

A real symmetric $n \times n$ matrix $A$ is called **nowhere-zero** if $a_{ij} \neq 0$ for all $i, j \in \{1, \ldots, n\}$ (including diagonal entries). The inverse eigenvalue problem for nowhere-zero matrices asks:

> For which multisets $\{\lambda_1, \ldots, \lambda_n\}$ does there exist a nowhere-zero real symmetric matrix with that spectrum?

### Necessary and Sufficient Condition

A nowhere-zero real symmetric matrix with eigenvalues $\lambda_1, \ldots, \lambda_n$ exists **if and only if** at least two of the eigenvalues are distinct. (If all eigenvalues are equal to $\lambda$, then $A = \lambda I$, which has zero off-diagonal entries.)

### The Algorithm

The construction proceeds by induction on $n$:

1. **Base case**: Find the first two distinct values $a = \lambda_1$ and $b$ (the smallest value different from $a$). If $b$ appears at position $m$, construct:
$$B = \frac{b - a}{m} \cdot J_m + a \cdot I_m$$
where $J_m$ is the $m \times m$ all-ones matrix. This matrix has eigenvalue $b$ with multiplicity 1 and $a$ with multiplicity $m-1$.

2. **Inductive step**: For each remaining eigenvalue $\lambda_k$:
   - Form the direct sum $\begin{bmatrix} \lambda_k & 0 \\ 0 & B \end{bmatrix}$
   - Apply a $2 \times 2$ Givens rotation $Q = \frac{1}{\sqrt{c^2+d^2}}\begin{bmatrix} c & -d \\ d & c \end{bmatrix} \oplus I$ (for nonzero $c, d$) to get $B \leftarrow Q^T \begin{bmatrix} \lambda_k & 0 \\ 0 & B \end{bmatrix} Q$
   - This fills in the first row and column with nonzero entries while preserving the spectrum.

![Nowhere-Zero Matrix Results](nowhere_zero_result.png)

The figure shows:
- **Left**: The constructed $6 \times 6$ nowhere-zero symmetric matrix with eigenvalues $\{1, 1, 1, 3, 3, 6\}$.
- **Center**: Verification that all entries are nonzero (green cells).
- **Right**: Comparison of desired vs. achieved eigenvalues.

## Usage (SageMath)

```python
A = nonwhere_zero_matrix_with_spectrum([1, 1, 1, 3, 3, 6])
A.n(16)
```

## Reference

The algorithm is an implementation of the proof of **Theorem 3.1** of:

> *The combinatorial inverse eigenvalue problems: complete graphs and small graphs with strict inequality*,
> W. Barrett, A. Lazenby, N. Malloy, C. Nelson, W. Sexton,
> Electronic Journal of Linear Algebra, 656--672 (26), 2013.

## Files

- `nowherezeromatrixconstruction` -- SageMath source code with the `nonwhere_zero_matrix_with_spectrum()` function
- `LICENSE` -- License file
