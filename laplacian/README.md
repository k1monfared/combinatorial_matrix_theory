# Laplacian Matrices of Signed Graphs

This directory contains projects studying the spectral properties of **Laplacian matrices of signed graphs**, particularly how the inertia (the triple $(n_+, n_0, n_-)$ of positive, zero, and negative eigenvalue counts) changes as edge weights vary.

## Projects

### [laplacian_eigenvalue_crossings](laplacian_eigenvalue_crossings/) -- Eigenvalue Crossings
Given a signed graph, realizes all possible spectra of its Laplacian matrices by varying negative edge weights. Tracks eigenvalue crossings through zero and computes the flexibility $\tau$, which equals the number of such crossings. Implements the theory of Bronski and DeVille (SIAM J. Appl. Math., 2014). Written in **MATLAB**.

### [laplacian_inertia](laplacian_inertia/) -- Laplacian Inertias of Weighted Signed Graphs
A comprehensive SageMath library for computing achievable inertias of signed graph Laplacians. Includes functions for constructing signed graphs, computing symbolic Laplacian matrices, evaluating the flexibility polynomial $M(\Gamma(t))$ via labeled spanning trees, and enumerating all signings of a graph up to isomorphism. Accompanied by a detailed Jupyter/SageMath notebook. Written in **SageMath**.

## Key Concept: Flexibility

The **flexibility** of a signed graph $\Sigma$ on $n$ vertices with $c$ connected components is:
$$\tau(\Sigma) = n + c - c_+ - c_-$$

where $c_+$ and $c_-$ are the numbers of connected components of the positive and negative subgraphs. The flexibility determines how many distinct inertias the signed Laplacian can achieve as edge weights vary.
