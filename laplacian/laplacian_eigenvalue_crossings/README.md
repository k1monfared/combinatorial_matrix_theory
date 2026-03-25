# Laplacian Eigenvalue Crossings

## Overview

For a given **signed graph** (a graph with edges labeled $+$ or $-$), this code realizes all the possible spectra of weighted Laplacian matrices, tracking eigenvalue crossings as negative edge weights vary. The maximum nullity achieved is 2, and the number of crossings equals the **flexibility** $\tau$ of the signed graph.

## Mathematical Background

### Signed Graphs and Laplacians

A **signed graph** $\Sigma = (G, \sigma)$ consists of an underlying graph $G$ and a signing $\sigma: E(G) \to \{+, -\}$. Given a signing, the edges are partitioned into positive edges $E^+$ and negative edges $E^-$.

The **signed Laplacian** is constructed as:
$$L(t) = L_+ - t \cdot L_-$$

where $L_+ = D_+ - A_+$ is the Laplacian of the positive subgraph and $L_- = D_- - A_-$ is the Laplacian of the negative subgraph (with random positive weights on the negative edges). As $t$ increases from 0:
- At $t = 0$, we have just $L_+$ (all eigenvalues non-negative, with nullity = number of connected components of $G^+$).
- As $t$ increases, eigenvalues of $L(t)$ decrease, and some cross zero.
- Each zero crossing corresponds to a change in the **inertia** $(n_+, n_0, n_-)$ of the signed Laplacian.

### Flexibility

The **flexibility** of a signed graph $\Sigma$ on $n$ vertices is:
$$\tau(\Sigma) = n + 1 - c_+ - c_-$$

where $c_+$ and $c_-$ are the numbers of connected components of the positive and negative subgraphs, respectively. The flexibility equals the number of eigenvalue crossings through zero.

### Avoidance of Crossing

An interesting phenomenon visible in the eigenvalue plots is the **avoidance of crossing** (also known as the von Neumann-Wigner theorem): for generic one-parameter families of real symmetric matrices, eigenvalues tend to repel each other rather than cross. When two eigenvalues approach each other, they typically "bounce off" without actually becoming equal. Crossings through zero are forced by the structure of the Laplacian.

## Results

The original MATLAB output:

![Signed Graph](signed_graph.png)
![Eigenvalue Spectra](spectra.png)

Python reproduction demonstrating the same phenomenon:

![Eigenvalue Crossings (Python)](eigenvalue_crossings_python.png)

The vertical black lines mark the values of $t$ where an eigenvalue crosses zero, changing the inertia of $L(t)$.

## Usage (MATLAB)

```matlab
% Create a random signed graph
n = 10;
R = rand(n,n);
R = (R + R') / 2;
R = R - diag(diag(R));
density = 0.6;
A = (R > 1 - density/2) - (R < density/2);

% Compute eigenvalue crossings
[E, LpLn, crossings, F] = laplacian_eigenvalue_crossings(A);

% Find matrices with double zero eigenvalues
LP = LpLn(:,1:size(A,1));
LN = LpLn(:,size(A,1)+1:end);
for t = crossings
    L = LP - t * LN;
    eig(L)
end
```

## Reference

Based on the work of:

> *Spectral Theory for Dynamics on Graphs Containing Attractive and Repulsive Interactions*,
> Jared Bronski and Lee DeVille,
> SIAM Journal of Applied Mathematics, 74(1), 2014, pp. 83--105.

See also: *Linear Algebra and Its Applications* by Peter Lax for background on avoidance of crossing.

## Files

- `laplacian_eigenvalue_crossings.m` -- Main MATLAB function
- `laplacian.m` -- Helper function to compute the Laplacian of an adjacency matrix
- `vline.m` -- Helper function to draw vertical lines on MATLAB plots
- `distinguishable_colors.m` -- Color generation utility by Timothy E. Holy
- `adjacency_matrix.png`, `signed_graph.png`, `spectra.png` -- Sample outputs from MATLAB
- `LICENSE` -- License file
