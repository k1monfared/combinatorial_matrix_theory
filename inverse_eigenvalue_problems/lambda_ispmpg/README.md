# Lambda-ISPMPG: Inverse Spectral Problem for Structured Matrix Polynomials and Graphs

## Overview

Given a list of $k$ graphs $G_0, G_1, \ldots, G_{k-1}$ on $n$ vertices and a list of $nk$ distinct real numbers $\lambda_1, \ldots, \lambda_{nk}$, the **Lambda-ISPMPG** asks:

> Does there exist a monic matrix polynomial $P(z) = B_0 + B_1 z + \cdots + B_{k-1} z^{k-1} + I z^k$ such that the graph of each coefficient matrix $B_i$ is $G_i$ and the **proper values** (eigenvalues of the linearization) are $\lambda_1, \ldots, \lambda_{nk}$?

## Mathematical Background

### Matrix Polynomials

A **matrix polynomial** of degree $k$ and size $n$ is:
$$P(z) = B_0 + B_1 z + B_2 z^2 + \cdots + B_{k-1} z^{k-1} + A_0 z^k$$

where $B_i$ are $n \times n$ real symmetric matrices and $A_0$ (the leading coefficient) is typically taken to be the identity matrix.

### Linearization

The **proper values** of $P(z)$ are the eigenvalues of its **companion linearization**:
$$L = \begin{bmatrix} 0 & I & 0 & \cdots & 0 \\ 0 & 0 & I & \cdots & 0 \\ \vdots & & & \ddots & \vdots \\ 0 & 0 & 0 & \cdots & I \\ -B_0 & -B_1 & -B_2 & \cdots & -B_{k-1} \end{bmatrix}$$

This is a $(k \cdot n) \times (k \cdot n)$ matrix, and its $kn$ eigenvalues are the proper values of the matrix polynomial.

### The Jacobian Method

The algorithm extends the Newton/Jacobian approach to matrix polynomials:

1. Start with diagonal coefficient matrices whose linearization has the desired eigenvalues.
2. Perturb off-diagonal entries according to the graph structures.
3. Apply Newton's method on the diagonal entries to adjust the proper values toward the target.

![Lambda-ISPMPG Results](lambda_ispmpg_result.png)

The figure shows:
- **Left**: The path graph $P_4$ serving as the graph structure for coefficient matrices.
- **Center**: The proper values of the resulting matrix polynomial.
- **Right**: The block structure of the companion linearization matrix.

## Usage (SageMath)

```python
n = 4
G = [graphs.PathGraph(n), graphs.PathGraph(n)]
Lambda = [-2, -4, -6, -8, -10, -12, -14, -16]
B = lambda_qiep(G, Lambda, iter=100, epsilon=0.5)
check_output_lambda_ispmpg(B, precision=5, latex=False, verbose=True)
```

## Files

- `lambda_ispmpg` -- Main SageMath source code with `linearize_matrix_polynomial()`, `lambda_qiep()`, and verification functions
