# Inverse Eigenvalue Problems

This directory contains implementations of several **structured inverse eigenvalue problems** (SIEPs). These problems ask: given a graph $G$ and a set of desired spectral data, can one construct a real symmetric matrix $A$ whose off-diagonal zero/nonzero pattern matches $G$ and whose spectrum matches the given data?

## Projects

### [lambda_siep](lambda_siep/) -- The Lambda-SIEP
Solves the basic structured inverse eigenvalue problem: given a graph $G$ and eigenvalues $\lambda_1, \ldots, \lambda_n$, find a symmetric matrix with graph $G$ and those eigenvalues. Uses Newton's method (the Jacobian method) on the diagonal entries.

### [lambda_mu_for_trees](lambda_mu_for_trees/) -- The Lambda-Mu Problem for Trees
Solves a more constrained problem on trees: prescribe both the eigenvalues of $A$ and the eigenvalues of the principal submatrix $A(i)$ obtained by deleting vertex $i$. Uses a recursive algorithm based on partial fraction decomposition, exploiting the Cauchy interlacing theorem.

### [lambda_tau_for_trees](lambda_tau_for_trees/) -- The Lambda-Tau Problem for Trees
Extends the lambda-mu problem to prescribe eigenvalues of $A$ and of $A(\{r,s\})$ (deleting two adjacent vertices). Uses second-order interlacing inequalities and reduces to two lambda-mu subproblems on the subtrees.

### [lambda_ispmpg](lambda_ispmpg/) -- Inverse Spectral Problem for Matrix Polynomials and Graphs
Generalizes the SIEP to **matrix polynomials**: given graphs $G_0, \ldots, G_{k-1}$ for the coefficient matrices and desired proper values, construct a monic matrix polynomial $P(z) = B_0 + B_1 z + \cdots + I z^k$ with those properties.

### [nowherezeromatrixconstruction](nowherezeromatrixconstruction/) -- Nowhere-Zero Matrix Construction
Constructs a real symmetric matrix with **no zero entries** (complete graph) having prescribed eigenvalues. The only requirement is that at least two eigenvalues are distinct.

## Common Reference

The lambda_siep, lambda_mu_for_trees, and lambda_tau_for_trees projects are implementations from:

> *The Jacobian Method: The Art Of Finding More Needles in Nearby Haystacks*,
> Keivan Hassani Monfared (PhD dissertation, PhD advisor: Bryan L. Shader),
> University of Wyoming, Laramie, WY, 2014.

All code is written in **SageMath**.
