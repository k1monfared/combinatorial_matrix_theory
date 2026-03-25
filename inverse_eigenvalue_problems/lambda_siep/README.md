# Lambda-SIEP: The Structured Inverse Eigenvalue Problem

## Overview

Given a graph $G$ on $n$ vertices and a list of $n$ distinct real numbers $\lambda_1, \lambda_2, \ldots, \lambda_n$, the **Lambda Structured Inverse Eigenvalue Problem (Lambda-SIEP)** asks:

> Does there exist a real symmetric matrix $A$ whose graph is $G$ and whose eigenvalues are exactly $\lambda_1, \lambda_2, \ldots, \lambda_n$?

The *graph* of a real symmetric matrix $A$, denoted $G(A)$, is the graph on $n$ vertices where vertices $i$ and $j$ are adjacent if and only if $a_{ij} \neq 0$ (for $i \neq j$).

## Mathematical Background

The algorithm uses the **Jacobian method** (Newton's method applied to the inverse eigenvalue problem):

1. **Starting point**: Begin with $B = \text{diag}(\lambda_1, \ldots, \lambda_n) + \varepsilon \cdot A_G$, where $A_G$ is the adjacency matrix of $G$ and $\varepsilon$ is a small perturbation parameter.

2. **Function to solve**: Define $f: \mathbb{R}^n \to \mathbb{R}^n$ mapping diagonal entries of $B$ to the coefficients of its characteristic polynomial. We seek to solve $f(d) = c$, where $c$ are the coefficients of $\prod_{i=1}^{n}(x - \lambda_i)$.

3. **Newton iteration**: At each step, compute the Jacobian $J$ of $f$ with respect to the diagonal entries, and update:
$$d_{k+1} = d_k - J^{-1}(f(d_k) - c)$$

4. **Convergence**: Under suitable conditions (when $\varepsilon$ is small enough and the eigenvalues are sufficiently separated), Newton's method converges quadratically to a solution.

## Results

![Lambda-SIEP Results](lambda_siep_result.png)

The figure shows:
- **Left**: The constructed real symmetric matrix $A$ with graph $K_5$ (complete graph on 5 vertices) and prescribed eigenvalues $\{1, 2, 3, 4, 5\}$.
- **Center**: Comparison of desired vs. achieved eigenvalues, confirming the algorithm produces exact results.
- **Right**: The complete graph $K_5$ that serves as the graph constraint.

## Usage (SageMath)

```python
G = graphs.CompleteGraph(5)
L = [1, 2, 3, 4, 5]
A = lambda_siep(G, L, iter=1000, epsilon=0.1)
check_output_lambda_siep(A, precision=32)
```

## Reference

This is the SageMath code for **Chapter 2** of:

> *The Jacobian Method: The Art Of Finding More Needles in Nearby Haystacks*,
> Keivan Hassani Monfared (PhD dissertation, PhD advisor: Bryan L. Shader),
> University of Wyoming, Laramie, WY, 2014.

## Files

- `lambda_siep` -- Main SageMath source code with the `lambda_siep()` solver and `check_output_lambda_siep()` verification function
- `example` -- Example usage with $K_5$ and eigenvalues $\{1,2,3,4,5\}$
