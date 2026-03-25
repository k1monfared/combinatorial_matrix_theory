# Lambda-Tau SIEP for Trees

## Overview

Given a tree $T$ on $n$ vertices, an edge $\{r, s\}$ of $T$, a list of $n$ distinct real numbers $\lambda_1 < \lambda_2 < \cdots < \lambda_n$, and a list of $n-2$ distinct real numbers $\tau_1 < \tau_2 < \cdots < \tau_{n-2}$, the **Lambda-Tau Structured Inverse Eigenvalue Problem for Trees** asks:

> Does there exist a real symmetric matrix $A$ whose graph is $T$, whose eigenvalues are $\lambda_1, \ldots, \lambda_n$, and whose principal submatrix $A(\{r,s\})$ (obtained by deleting rows and columns $r$ and $s$) has eigenvalues $\tau_1, \ldots, \tau_{n-2}$?

## Mathematical Background

### Second-Order Interlacing

The necessary condition for this problem is the **second-order Cauchy interlacing**:
$$\lambda_i \leq \tau_i \leq \lambda_{i+2}, \quad \text{for } i = 1, \ldots, n-2$$

### Key Concepts

- **Tau pairings**: Consecutive pairs $(\tau_i, \tau_{i+1})$ where no $\lambda_k$ lies between them. The number of tau pairings $k$ must satisfy $n_1 \geq k$ and $n_2 \geq k$, where $n_1$ and $n_2$ are the sizes of the two subtrees obtained by deleting edge $\{r,s\}$.

- **The rational function approach**: Consider
$$h(x) = \frac{\prod_{i=1}^{n}(x - \lambda_i)}{\prod_{i=1}^{n-2}(x - \tau_i)}$$
The algorithm finds the maximum of the negative local extrema $\varepsilon$ of $h$. The roots of $h(x) + \varepsilon$ give intermediate eigenvalues $\mu_i$ which are then partitioned to the two subtrees.

### Algorithm

1. Delete edge $\{r,s\}$ to obtain two subtrees $T_1$ (containing $r$) and $T_2$ (containing $s$).
2. Find $\varepsilon$ from the rational function $h(x)$.
3. Compute $\mu_1, \ldots, \mu_{n-1}$ as roots of $h(x) + \varepsilon$.
4. Partition the $\mu_i$ and $\tau_i$ into lists for each subtree.
5. Apply the **Lambda-Mu algorithm** independently to each subtree.
6. Combine the resulting matrices and set $a_{rs} = a_{sr} = \sqrt{\varepsilon}$.

![Lambda-Tau Interlacing](lambda_tau_interlacing.png)

The figure shows:
- **Left**: The second-order interlacing pattern, where each $\tau_i$ must lie between $\lambda_i$ and $\lambda_{i+2}$.
- **Right**: A tree with the edge $\{1,2\}$ (red) to be deleted, splitting the tree into two subtrees.

## Usage (SageMath)

```python
G = Graph(graphs.PetersenGraph().min_spanning_tree())

L = [-3, -2, 2, 3, 6, 8, 9, 11, 15, 19]
T = [-1, 1, 4, 5, 7, 10, 12, 14]
r = 1
s = 2

A = lambda_tau_for_tree(G, L, T, r, s)
check_output_lambda_tau_for_tree(A, r, s, precision=12)
```

## Reference

This is the SageMath code for **Chapter 4** of:

> *The Jacobian Method: The Art Of Finding More Needles in Nearby Haystacks*,
> Keivan Hassani Monfared (PhD dissertation, PhD advisor: Bryan L. Shader),
> University of Wyoming, Laramie, WY, 2014.

## Files

- `lambda_tau_for_trees` -- Main SageMath source code with the solver and the Lambda-Mu dependency
- `example` -- Example usage on a spanning tree of the Petersen graph
- `LICENSE` -- License file
