# Lambda-Mu SIEP for Trees

## Overview

Given a tree $T$ on $n$ vertices, a vertex $i$ of $T$, a list of $n$ distinct real numbers $\lambda_1 < \lambda_2 < \cdots < \lambda_n$, and a list of $n-1$ distinct real numbers $\mu_1 < \mu_2 < \cdots < \mu_{n-1}$, the **Lambda-Mu Structured Inverse Eigenvalue Problem for Trees** asks:

> Does there exist a real symmetric matrix $A$ whose graph is $T$, whose eigenvalues are $\lambda_1, \ldots, \lambda_n$, and whose principal submatrix $A(i)$ (obtained by deleting the $i$-th row and column) has eigenvalues $\mu_1, \ldots, \mu_{n-1}$?

## Mathematical Background

### Cauchy Interlacing Theorem

A necessary condition is the **strict interlacing** of the two spectra:
$$\lambda_1 < \mu_1 < \lambda_2 < \mu_2 < \cdots < \mu_{n-1} < \lambda_n$$

This follows from the Cauchy interlacing theorem for symmetric matrices and their principal submatrices.

### The Recursive Algorithm

The algorithm exploits the tree structure recursively:

1. **Diagonal entry**: $a_{ii} = \sum_{k=1}^{n} \lambda_k - \sum_{k=1}^{n-1} \mu_k$ (difference of traces).

2. **Partial fraction decomposition**: Compute the rational function
$$\frac{\prod_{k=1}^{n}(x - \lambda_k)}{\prod_{k=1}^{n-1}(x - \mu_k)} = (x - a_{ii}) + \sum_{k=1}^{n-1} \frac{b_k}{x - \mu_k}$$
where each $b_k$ is determined by the residues.

3. **Off-diagonal entries**: For each connected component of $T \setminus \{i\}$, the entry $a_{i,j_i}$ (connecting vertex $i$ to the component) is $\sqrt{v/w}$ where $v/w$ is the leading coefficient ratio of the partial fraction sum over that component.

4. **Recursion**: The eigenvalues for the subproblem on each component are the roots of the numerator of the corresponding partial fraction sum.

![Lambda-Mu Interlacing](lambda_mu_interlacing.png)

The figure shows:
- **Left**: The strict interlacing pattern between eigenvalues $\lambda_i$ of the full matrix and eigenvalues $\mu_i$ of the principal submatrix.
- **Right**: A spanning tree of the Petersen graph with the vertex to be deleted (vertex 1) highlighted in red.

## Usage (SageMath)

```python
G = Graph(graphs.PetersenGraph().min_spanning_tree())

L = [-3, -1, 2, 4, 6, 8, 11, 15, 19, 23]
M = [-2, 1, 3, 5, 7, 10, 12, 17, 21]
i = 1

A = lambda_mu_for_tree(G, L, M, i)
check_output_lambda_mu_for_tree(A, i, precision=12)
```

## Reference

This is the SageMath code for **Chapter 3** of:

> *The Jacobian Method: The Art Of Finding More Needles in Nearby Haystacks*,
> Keivan Hassani Monfared (PhD dissertation, PhD advisor: Bryan L. Shader),
> University of Wyoming, Laramie, WY, 2014.

## Files

- `lambda_mu_for_trees` -- Main SageMath source code with recursive solver and verification functions
- `example` -- Example usage on a spanning tree of the Petersen graph
- `LICENSE` -- License file
