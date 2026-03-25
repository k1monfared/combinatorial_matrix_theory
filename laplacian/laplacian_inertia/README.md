# Laplacian Inertias of Weighted Signed Graphs

## Overview

This project provides a comprehensive SageMath library for studying the **inertia** of Laplacian matrices of weighted signed graphs. The inertia of a matrix is the triple $(n_+, n_0, n_-)$ counting the number of positive, zero, and negative eigenvalues. The central question is:

> For a given signed graph $\Sigma$, what inertias $(n_+, n_0, n_-)$ are achievable by varying the positive edge weights?

## Mathematical Background

### Signed Graphs

A **signed graph** $\Sigma = (G, \sigma)$ consists of:
- An underlying graph $G = (V, E)$
- A signing function $\sigma: E \to \{+, -\}$

Edges labeled $+$ are drawn in **black** and edges labeled $-$ are drawn in **red** in the visualizations.

### Signed Laplacian

For a weighted signed graph with positive edge weights $w_{ij} > 0$, the **signed Laplacian** is:
$$L(\Sigma, w)_{ij} = \begin{cases} -\sigma(ij) \cdot w_{ij} & \text{if } i \neq j \text{ and } ij \in E \\ 0 & \text{if } i \neq j \text{ and } ij \notin E \\ -\sum_{k \neq i} L_{ik} & \text{if } i = j \end{cases}$$

The diagonal entries ensure that each row (and column) sums to zero.

### Flexibility $\tau$

The **flexibility** of a signed graph $\Sigma$ is:
$$\tau(\Sigma) = n + c - c_+ - c_-$$

where:
- $n$ is the number of vertices
- $c$ is the number of connected components of the underlying graph
- $c_+$ is the number of connected components of the positive subgraph
- $c_-$ is the number of connected components of the negative subgraph

The flexibility determines the range of achievable inertias:
- $c_- - c \leq n_- \leq n - c_+$
- $c_+ - c \leq n_+ \leq n - c_-$
- $n_+ + n_- + n_0 = n$

### The Polynomial $M(\Gamma(t))$

For a one-parameter family of signed Laplacians $L(t) = L_+ - t \cdot L_-$, the **flexibility polynomial** is:
$$M(\Gamma(t)) = \frac{1}{n} \cdot \text{charPoly}(L(t))\bigg|_{x=0} = \frac{1}{n} \det(L(t))$$

This polynomial encodes when the nullity changes, and its factorization reveals the structure of the eigenvalue crossings.

### Labeled Spanning Trees

The flexibility polynomial can also be expressed as a sum over **labeled spanning trees** $T$ of the signed graph:
$$M(\Gamma(t)) = \sum_{T} \left(\prod_{e \in E^+(T)} w_e\right) \cdot \left(\prod_{e \in E^-(T)} (-t \cdot w_e)\right)$$

grouping terms by the number of negative edges in each spanning tree.

## Results

![Laplacian Inertia Analysis](laplacian_inertia_result.png)

The figure shows (for the signed complete graph $K_5$ with alternating signs):
- **Top left**: The signed graph (black = positive edges, red dashed = negative edges).
- **Top right**: The signed Laplacian matrix at $t = 1$.
- **Bottom left**: Evolution of all eigenvalues as $t$ varies, showing crossings through zero.
- **Bottom right**: The inertia triple $(n_+, n_0, n_-)$ as a function of $t$.

![Flexibility Polynomial](flexibility_polynomial.png)

The flexibility polynomial $M(\Gamma(t)) = \det(L_+ - tL_-)/n$ as a function of $t$. The zeros of this polynomial correspond to the values of $t$ where the signed Laplacian becomes singular.

## Provided Functions (SageMath)

### Graph Construction
- `signed_graph(A)` -- Create a signed graph from a weighted adjacency matrix or dictionary
- `plot_signed_graph(G)` -- Visualize with black/red edges and flexibility in the title

### Graph Operations
- `graph_dot(G, H, u, v)` -- Dot product of signed graphs (identification of vertices)
- `graph_disjoint_union(G, H)` -- Disjoint union of signed graphs
- `graph_wedge_plus(G, H)` / `graph_wedge_minus(G, H)` -- Wedge operations
- `bicomplete_wedge_minus(m, n)` -- Construct $K_m \vee^- K_n$

### Laplacian Analysis
- `build_variables_laplacian(pos, neg)` -- Construct symbolic Laplacian with variable edge weights
- `tau(G)` -- Compute flexibility, $c$, $c_+$, $c_-$
- `emm_of_gamma_of_tee(B)` -- Compute the flexibility polynomial $M(\Gamma(t))$
- `labeled_spanning_trees(G)` -- Enumerate all labeled spanning trees

### Enumeration
- `all_signed_graphs_with_tau(n)` -- All signed graphs on $n$ vertices (up to isomorphism) with their flexibilities
- `sign_with_tau(G)` -- All possible signings of a given graph with their flexibilities
- `all_graph_signings(G)` -- Generate all $2^m$ signings of a graph with $m$ edges

## Usage (SageMath)

```python
# Load all functions
all_functions = ! ls | grep .sage
for function in all_functions:
    load(function)

# Create and plot a signed graph from adjacency matrix
A = matrix([[ 0, 1,-7,-7],
            [ 1, 0, 1,-4],
            [-7, 1, 0, 1],
            [-7,-4, 1, 0]])
[G, GP, GN] = signed_graph(A)
plot_signed_graph(G)

# Compute flexibility
T = tau(G)
print('tau = %s, c = %s, c+ = %s, c- = %s' % T)

# Compute M(Gamma(t))
M = emm_of_gamma_of_tee(G)
show(M)
```

## Jupyter Notebook

The file `Laplacian inertias of weighted signed graphs.ipynb` contains a comprehensive interactive demonstration of all the functions, including:
- Creating signed graphs from adjacency matrices and dictionaries
- Computing Laplacian matrices with symbolic variables
- Graph operations (dot product, wedge)
- Evaluating $M(\Gamma(t))$ symbolically
- Enumerating all signed graphs and their flexibilities

## Files

### SageMath Library
- `signed_graph.sage` -- Signed graph construction from matrices or dictionaries
- `signed_ngbr_dict.sage` / `unsigned_ngbr_dict.sage` -- Neighbor dictionary utilities
- `signed_graph_negative.sage` -- Negative part extraction
- `plot_signed_graph.sage` -- Visualization with colored edges
- `tau.sage` -- Flexibility computation
- `build_variables.sage` / `build_variables_laplacian.sage` / `build_all_variables_laplacian.sage` -- Symbolic matrix construction
- `emm_of_gamma_of_tee.sage` / `emm_of_gamma_of_t.sage` -- Flexibility polynomial
- `labeled_spanning_trees.sage` -- Spanning tree enumeration
- `product_of_edge_weights.sage` -- Product of weights over spanning trees
- `number_of_negative_edges.sage` -- Count negative edges in a tree
- `nonzero_condition.sage` / `evaluate_cfs.sage` -- Coefficient evaluation
- `matrix_weights_to_vector.sage` -- Weight format conversion
- `polynomial_derivatives.sage` -- Derivative computation
- `omit_trailing_zeros.sage` -- Utility function
- `graph_dot.sage` / `graph_disjoint_union.sage` / `graph_wedge_plus.sage` / `graph_wedge_minus.sage` / `bicomplete_wedge_minus.sage` -- Graph operations
- `all_signings.sage` / `all_graph_signings.sage` / `all_signed_graphs_with_tau.sage` / `sign_with_tau.sage` -- Enumeration functions
- `find_nowhere_zero_solutions.sage` / `solve_with_nonzero_solutions.sage` -- Solution finding
- `draw_np_nm_lattice.sage` -- Lattice visualization

### Notebook and Data
- `Laplacian inertias of weighted signed graphs.ipynb` -- Interactive Jupyter/SageMath notebook
- `output_*.png`, `s1.png`, `s2.png` -- Pre-generated output images from the notebook
- `LICENSE` -- License file
