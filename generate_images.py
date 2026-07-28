#!/usr/bin/env python3
"""
Generate visualizations for all projects in the combinatorial matrix theory repository.
"""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.linalg import eigvalsh
import networkx as nx
import os

###############################################################################
# 1. Lambda-SIEP visualization
###############################################################################
def lambda_siep_numpy(adj, L, iterations=200, epsilon=0.1):
    """Solve the lambda-SIEP using Newton's method on diagonal entries."""
    n = len(L)
    L_arr = np.array(sorted(L), dtype=float)
    B = np.diag(L_arr) + epsilon * adj.astype(float)
    target_coeffs = np.poly(L_arr)[1:]
    for iteration in range(iterations):
        current_eigs = np.sort(eigvalsh(B))
        current_coeffs = np.poly(current_eigs)[1:]
        residual = current_coeffs - target_coeffs
        J = np.zeros((n, n))
        h = 1e-8
        for j in range(n):
            B_plus = B.copy()
            B_plus[j, j] += h
            eigs_plus = np.sort(eigvalsh(B_plus))
            coeffs_plus = np.poly(eigs_plus)[1:]
            J[:, j] = (coeffs_plus - current_coeffs) / h
        try:
            delta = np.linalg.solve(J, residual)
            B -= np.diag(delta)
        except np.linalg.LinAlgError:
            break
    return B

def generate_lambda_siep_images():
    outdir = "/home/k1/public/combinatorial_matrix_theory/inverse_eigenvalue_problems/lambda_siep"

    # Complete graph K5
    n = 5
    adj_K5 = np.ones((n, n)) - np.eye(n)
    L_desired = [1.0, 2.0, 3.0, 4.0, 5.0]
    A = lambda_siep_numpy(adj_K5, L_desired, iterations=500, epsilon=0.1)
    achieved_eigs = sorted(eigvalsh(A))

    fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
    im = axes[0].imshow(A, cmap='RdBu_r', aspect='equal')
    axes[0].set_title(r'Constructed Matrix $A$ with $G(A) = K_5$', fontsize=12)
    axes[0].set_xlabel('Column')
    axes[0].set_ylabel('Row')
    for i in range(n):
        for j in range(n):
            axes[0].text(j, i, f'{A[i,j]:.2f}', ha='center', va='center', fontsize=8,
                        color='white' if abs(A[i,j]) > 2 else 'black')
    plt.colorbar(im, ax=axes[0], shrink=0.8)

    axes[1].scatter(range(1, n+1), L_desired, s=120, marker='o', color='blue', label='Desired', zorder=3)
    axes[1].scatter(range(1, n+1), achieved_eigs, s=60, marker='x', color='red', linewidths=2, label='Achieved', zorder=4)
    axes[1].set_xlabel('Eigenvalue index')
    axes[1].set_ylabel('Eigenvalue')
    axes[1].set_title(r'$\Lambda$-SIEP: Desired vs Achieved Eigenvalues', fontsize=12)
    axes[1].legend()
    axes[1].grid(True, alpha=0.3)

    G = nx.complete_graph(5)
    pos = nx.circular_layout(G)
    nx.draw(G, pos, ax=axes[2], with_labels=True, node_color='lightblue',
            node_size=500, font_size=14, font_weight='bold',
            edge_color='steelblue', width=2)
    axes[2].set_title(r'Graph $K_5$ (Complete Graph)', fontsize=12)

    plt.tight_layout()
    plt.savefig(os.path.join(outdir, 'lambda_siep_result.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print(f"[lambda_siep] Desired: {L_desired}, Achieved: {[round(e,6) for e in achieved_eigs]}")

###############################################################################
# 2. Lambda-mu for trees visualization
###############################################################################
def generate_lambda_mu_images():
    outdir = "/home/k1/public/combinatorial_matrix_theory/inverse_eigenvalue_problems/lambda_mu_for_trees"

    # Demonstrate the interlacing property on a tree
    # For a tree T on n vertices with eigenvalues lambda_1 < ... < lambda_n
    # and vertex i deleted giving eigenvalues mu_1 < ... < mu_{n-1}
    # we need: lambda_1 < mu_1 < lambda_2 < mu_2 < ... < mu_{n-1} < lambda_n

    n = 8
    lambdas = np.array([-3, -1, 2, 4, 6, 8, 11, 15], dtype=float)
    mus = np.array([-2, 1, 3, 5, 7, 10, 12], dtype=float)

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    # Plot interlacing
    axes[0].scatter(lambdas, np.ones(n), s=150, marker='v', color='blue', label=r'$\lambda_i$ (eigenvalues of $A$)', zorder=3)
    axes[0].scatter(mus, np.zeros(n-1), s=150, marker='^', color='red', label=r'$\mu_i$ (eigenvalues of $A(i)$)', zorder=3)
    for k in range(n-1):
        axes[0].plot([lambdas[k], mus[k]], [1, 0], 'gray', alpha=0.4, linewidth=1)
        axes[0].plot([mus[k], lambdas[k+1]], [0, 1], 'gray', alpha=0.4, linewidth=1)
    axes[0].axhline(y=0.5, color='lightgray', linestyle='--', alpha=0.5)
    axes[0].set_yticks([0, 1])
    axes[0].set_yticklabels([r'$\mu$ (submatrix)', r'$\lambda$ (full matrix)'])
    axes[0].set_xlabel('Eigenvalue')
    axes[0].set_title(r'Cauchy Interlacing: $\lambda_1 < \mu_1 < \lambda_2 < \cdots < \mu_{n-1} < \lambda_n$', fontsize=11)
    axes[0].legend(loc='upper left')
    axes[0].grid(True, alpha=0.3, axis='x')

    # Draw a sample tree (Petersen graph spanning tree)
    T = nx.Graph()
    T.add_edges_from([(0,1),(1,2),(2,3),(3,4),(0,5),(1,6),(2,7),(3,8),(4,9)])
    pos = nx.spring_layout(T, seed=42)

    # Highlight vertex to delete
    node_colors = ['red' if node == 1 else 'lightblue' for node in T.nodes()]
    nx.draw(T, pos, ax=axes[1], with_labels=True, node_color=node_colors,
            node_size=500, font_size=12, font_weight='bold',
            edge_color='steelblue', width=2)
    axes[1].set_title(r'Spanning Tree of Petersen Graph (vertex $i=1$ in red)', fontsize=11)

    plt.tight_layout()
    plt.savefig(os.path.join(outdir, 'lambda_mu_interlacing.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print("[lambda_mu_for_trees] Image generated")

###############################################################################
# 3. Lambda-tau for trees visualization
###############################################################################
def generate_lambda_tau_images():
    outdir = "/home/k1/public/combinatorial_matrix_theory/inverse_eigenvalue_problems/lambda_tau_for_trees"

    # Demonstrate second-order interlacing
    n = 10
    lambdas = np.array([-3, -2, 2, 3, 6, 8, 9, 11, 15, 19], dtype=float)
    taus = np.array([-1, 1, 4, 5, 7, 10, 12, 14], dtype=float)

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    # Plot second-order interlacing
    axes[0].scatter(lambdas, np.ones(n)*1, s=120, marker='v', color='blue',
                   label=r'$\lambda_i$ (eigenvalues of $A$)', zorder=3)
    axes[0].scatter(taus, np.zeros(n-2), s=120, marker='^', color='green',
                   label=r'$\tau_i$ (eigenvalues of $A(\{r,s\})$)', zorder=3)

    # Show interlacing inequalities: tau_i between lambda_i and lambda_{i+2}
    for k in range(n-2):
        axes[0].fill_between([lambdas[k], lambdas[k+2]], [-0.15, -0.15], [1.15, 1.15],
                            alpha=0.05, color='gray')
        axes[0].plot([lambdas[k], taus[k]], [1, 0], 'gray', alpha=0.3, linewidth=1)
        axes[0].plot([taus[k], lambdas[k+2]], [0, 1], 'gray', alpha=0.3, linewidth=1)

    axes[0].set_yticks([0, 1])
    axes[0].set_yticklabels([r'$\tau$ (principal submatrix)', r'$\lambda$ (full matrix)'])
    axes[0].set_xlabel('Eigenvalue')
    axes[0].set_title(r'Second-Order Interlacing: $\lambda_i \leq \tau_i \leq \lambda_{i+2}$', fontsize=11)
    axes[0].legend(loc='upper left')
    axes[0].grid(True, alpha=0.3, axis='x')

    # Draw tree with edge to delete
    T = nx.Graph()
    T.add_edges_from([(0,1),(1,2),(2,3),(3,4),(0,5),(1,6),(2,7),(3,8),(4,9)])
    pos = nx.spring_layout(T, seed=42)

    edge_colors = ['red' if (1,2) == e or (2,1) == e else 'steelblue' for e in T.edges()]
    node_colors = ['red' if node in [1,2] else 'lightblue' for node in T.nodes()]
    nx.draw(T, pos, ax=axes[1], with_labels=True, node_color=node_colors,
            node_size=500, font_size=12, font_weight='bold',
            edge_color=edge_colors, width=[3 if c == 'red' else 2 for c in edge_colors])
    axes[1].set_title(r'Tree with edge $\{r,s\} = \{1,2\}$ (red) to delete', fontsize=11)

    plt.tight_layout()
    plt.savefig(os.path.join(outdir, 'lambda_tau_interlacing.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print("[lambda_tau_for_trees] Image generated")

###############################################################################
# 4. Nowhere-zero matrix construction visualization
###############################################################################
def nowhere_zero_matrix(L):
    """Construct a real symmetric nowhere-zero matrix with given eigenvalues."""
    L = sorted(L)
    n = len(L)
    if L[0] == L[-1]:
        return None

    # Find first distinct pair
    a = L[0]
    count = 0
    for i, val in enumerate(L):
        if val > a:
            b = val
            count = i + 1
            break
        count = i + 1

    # Base case: rank-1 perturbation of scalar matrix
    B = (b - a) / count * np.ones((count, count)) + a * np.eye(count)

    c, d = 1.0, 1.0

    # Inductive step
    idx = count
    while idx < n:
        # Direct sum with next eigenvalue
        new_B = np.zeros((idx + 1, idx + 1))
        new_B[0, 0] = L[idx]
        new_B[1:, 1:] = B

        # Orthogonal rotation to make first row/column nonzero
        norm = np.sqrt(c**2 + d**2)
        Q = np.eye(idx + 1)
        Q[0, 0] = c / norm
        Q[0, 1] = -d / norm
        Q[1, 0] = d / norm
        Q[1, 1] = c / norm

        B = Q.T @ new_B @ Q
        idx += 1

    return B

def generate_nowhere_zero_images():
    outdir = "/home/k1/public/combinatorial_matrix_theory/inverse_eigenvalue_problems/nowherezeromatrixconstruction"

    L = [1, 1, 1, 3, 3, 6]
    A = nowhere_zero_matrix(L)
    achieved = sorted(np.linalg.eigvalsh(A))

    fig, axes = plt.subplots(1, 3, figsize=(16, 5))

    # Heatmap of the matrix
    im = axes[0].imshow(A, cmap='RdBu_r', aspect='equal')
    axes[0].set_title(f'Nowhere-Zero Symmetric Matrix\n(eigenvalues: {L})', fontsize=11)
    n = len(L)
    for i in range(n):
        for j in range(n):
            axes[0].text(j, i, f'{A[i,j]:.2f}', ha='center', va='center', fontsize=7,
                        color='white' if abs(A[i,j]) > 2 else 'black')
    plt.colorbar(im, ax=axes[0], shrink=0.8)

    # Check all entries are nonzero
    axes[1].imshow(np.abs(A) > 1e-10, cmap='RdYlGn', aspect='equal')
    axes[1].set_title('Entry Nonzero Check\n(green = nonzero)', fontsize=11)
    for i in range(n):
        for j in range(n):
            val = abs(A[i,j])
            axes[1].text(j, i, f'{val:.3f}', ha='center', va='center', fontsize=7)

    # Eigenvalue comparison
    axes[2].scatter(range(1, n+1), sorted(L), s=120, marker='o', color='blue', label='Desired', zorder=3)
    axes[2].scatter(range(1, n+1), achieved, s=60, marker='x', color='red', linewidths=2, label='Achieved', zorder=4)
    axes[2].set_xlabel('Eigenvalue index')
    axes[2].set_ylabel('Eigenvalue')
    axes[2].set_title('Desired vs Achieved Eigenvalues', fontsize=11)
    axes[2].legend()
    axes[2].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(os.path.join(outdir, 'nowhere_zero_result.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print(f"[nowherezeromatrixconstruction] Image generated")
    print(f"  All entries nonzero: {np.all(np.abs(A) > 1e-10)}")
    print(f"  Desired: {sorted(L)}, Achieved: {[round(e,6) for e in achieved]}")

###############################################################################
# 5. Lambda-ISPMPG visualization
###############################################################################
def generate_lambda_ispmpg_images():
    outdir = "/home/k1/public/combinatorial_matrix_theory/inverse_eigenvalue_problems/lambda_ispmpg"

    # Illustrate the concept: matrix polynomials P(z) = B0 + B1*z + I*z^2
    # where each Bi has a prescribed graph structure
    n = 4
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))

    # Draw path graph P4 (the graph structure for coefficients)
    G_path = nx.path_graph(4)
    pos = nx.circular_layout(G_path)
    nx.draw(G_path, pos, ax=axes[0], with_labels=True, node_color='lightyellow',
            node_size=500, font_size=14, font_weight='bold',
            edge_color='darkorange', width=2)
    axes[0].set_title(r'Graph $P_4$ for coefficient matrices $B_0, B_1$', fontsize=11)

    # Show the concept of linearization eigenvalues
    # For a degree-2 matrix polynomial: P(z) = B0 + B1*z + I*z^2
    # Linearization: L = [[0, I], [-B0, -B1]]
    # Eigenvalues of L are the "eigenvalues" of the matrix polynomial

    # Create sample matrices with path graph structure
    np.random.seed(42)
    B0 = np.diag([-2, -4, -6, -8]) + 0.5 * nx.to_numpy_array(G_path)
    B1 = np.diag([-10, -12, -14, -16]) + 0.5 * nx.to_numpy_array(G_path)
    I_n = np.eye(n)
    Z = np.zeros((n, n))

    # Linearization
    L_mat = np.block([
        [Z, I_n],
        [-B0, -B1]
    ])

    eigs = np.sort(np.linalg.eigvals(L_mat).real)

    axes[1].scatter(range(1, 2*n+1), eigs, s=100, marker='D', color='darkred', zorder=3)
    axes[1].axhline(y=0, color='gray', linestyle='--', alpha=0.5)
    axes[1].set_xlabel('Index')
    axes[1].set_ylabel('Proper value (real part)')
    axes[1].set_title(r'Proper Values of Matrix Polynomial $P(z) = B_0 + B_1 z + Iz^2$', fontsize=11)
    axes[1].grid(True, alpha=0.3)

    # Show the linearization matrix
    im = axes[2].imshow(L_mat, cmap='RdBu_r', aspect='equal')
    axes[2].set_title('Linearization Matrix', fontsize=11)
    plt.colorbar(im, ax=axes[2], shrink=0.8)
    # Draw grid lines to show block structure
    axes[2].axhline(y=n-0.5, color='black', linewidth=2)
    axes[2].axvline(x=n-0.5, color='black', linewidth=2)

    plt.tight_layout()
    plt.savefig(os.path.join(outdir, 'lambda_ispmpg_result.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print("[lambda_ispmpg] Image generated")

###############################################################################
# 6. Laplacian eigenvalue crossings visualization
###############################################################################
def generate_laplacian_crossings_images():
    outdir = "/home/k1/public/combinatorial_matrix_theory/laplacian/laplacian_eigenvalue_crossings"

    np.random.seed(42)
    n = 8

    # Create a random signed graph
    R = np.random.rand(n, n)
    R = (R + R.T) / 2
    R -= np.diag(np.diag(R))
    density = 0.5
    A_signed = (R > 1 - density/2).astype(float) - (R < density/2).astype(float)
    np.fill_diagonal(A_signed, 0)

    # Positive and negative parts
    AP = (A_signed > 0).astype(float)
    AN_weights = np.random.rand(n, n)
    AN_weights = 1 + (AN_weights + AN_weights.T) / 2
    AN = AN_weights * (A_signed < 0).astype(float)

    # Laplacians
    LP = np.diag(AP.sum(axis=1)) - AP
    LN = np.diag(AN.sum(axis=1)) - AN

    # Number of connected components
    G_pos = nx.from_numpy_array(AP)
    G_neg = nx.from_numpy_array((A_signed < 0).astype(float))
    cp = nx.number_connected_components(G_pos)
    cn = nx.number_connected_components(G_neg)
    tau_val = n + 1 - cp - cn

    # Sweep t from 0 to find crossings
    epsilon = 0.005
    t_vals = [0]
    E_list = [np.sort(eigvalsh(LP))]
    crossings = []
    ncrossed = 0
    t = 0
    threshold = 1e-8

    while ncrossed < max(tau_val, 1) and t < 20:
        t += epsilon
        L = LP - t * LN
        eigs = np.sort(eigvalsh(L))
        E_list.append(eigs)
        t_vals.append(t)
        if np.sum(E_list[-2] > threshold) > np.sum(eigs > threshold):
            ncrossed += 1
            crossings.append(t - epsilon / 2)

    # Continue a bit after last crossing
    for _ in range(200):
        t += epsilon
        L = LP - t * LN
        eigs = np.sort(eigvalsh(L))
        E_list.append(eigs)
        t_vals.append(t)

    E_arr = np.array(E_list)
    t_arr = np.array(t_vals)

    fig, axes = plt.subplots(1, 2, figsize=(14, 5.5))

    # Draw the signed graph
    G_full = nx.from_numpy_array(np.abs(A_signed))
    pos = nx.circular_layout(G_full)
    pos_edges = [(i, j) for i in range(n) for j in range(i+1, n) if A_signed[i,j] > 0]
    neg_edges = [(i, j) for i in range(n) for j in range(i+1, n) if A_signed[i,j] < 0]

    nx.draw_networkx_nodes(G_full, pos, ax=axes[0], node_color='white', edgecolors='black', node_size=400)
    nx.draw_networkx_labels(G_full, pos, ax=axes[0], font_size=10)
    nx.draw_networkx_edges(G_full, pos, edgelist=pos_edges, ax=axes[0], edge_color='black', width=2)
    nx.draw_networkx_edges(G_full, pos, edgelist=neg_edges, ax=axes[0], edge_color='red', width=2, style='dashed')
    axes[0].set_title(f'Signed Graph (n={n}, $c_+$={cp}, $c_-$={cn}, $\\tau$={tau_val})\nBlack=positive, Red=negative', fontsize=11)
    axes[0].axis('off')

    # Plot eigenvalue crossings
    colors = plt.cm.tab10(np.linspace(0, 1, n))
    for i in range(n):
        axes[1].plot(t_arr, -E_arr[:, i], color=colors[i], linewidth=1.5)

    for c in crossings:
        axes[1].axvline(x=c, color='black', linestyle='--', linewidth=1, alpha=0.7)

    axes[1].axhline(y=0, color='gray', linestyle='-', linewidth=0.5, alpha=0.5)
    axes[1].set_xlabel('$t$ (weight parameter)')
    axes[1].set_ylabel('Eigenvalues of $L_+ - t L_-$')
    axes[1].set_title(f'Laplacian Eigenvalue Crossings ($\\tau={tau_val}$ crossings)', fontsize=11)
    axes[1].grid(True, alpha=0.2)

    plt.tight_layout()
    plt.savefig(os.path.join(outdir, 'eigenvalue_crossings_python.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print(f"[laplacian_eigenvalue_crossings] Image generated (tau={tau_val})")

###############################################################################
# 7. Laplacian inertia of signed graphs visualization
###############################################################################
def generate_laplacian_inertia_images():
    outdir = "/home/k1/public/combinatorial_matrix_theory/laplacian/laplacian_inertia"

    # Create a signed graph K_3,3 with negative complete bipartite
    # Demonstrate concept: signed graph Laplacian and its inertia

    # Example: K5 with some negative edges (Petersen-like signing)
    n = 5
    # Signed adjacency: positive cycle + negative "star"
    A = np.array([
        [ 0,  1, -1, -1,  1],
        [ 1,  0,  1, -1, -1],
        [-1,  1,  0,  1, -1],
        [-1, -1,  1,  0,  1],
        [ 1, -1, -1,  1,  0]
    ], dtype=float)

    AP = (A > 0).astype(float)
    AN = (A < 0).astype(float)

    LP = np.diag(AP.sum(axis=1)) - AP
    LN = np.diag(AN.sum(axis=1)) - AN

    # Sweep t and compute inertias
    t_vals = np.linspace(0, 3, 600)
    n_pos = []
    n_neg = []
    n_zero = []
    all_eigs = []

    for t in t_vals:
        L = LP - t * LN
        L = (L + L.T) / 2  # ensure symmetry
        eigs = eigvalsh(L)
        all_eigs.append(eigs)
        threshold = 1e-8
        np_count = np.sum(eigs > threshold)
        nn_count = np.sum(eigs < -threshold)
        nz_count = n - np_count - nn_count
        n_pos.append(np_count)
        n_neg.append(nn_count)
        n_zero.append(nz_count)

    all_eigs = np.array(all_eigs)

    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    # Draw signed graph
    G = nx.from_numpy_array(np.abs(A))
    pos = nx.circular_layout(G)
    pos_edges = [(i,j) for i in range(n) for j in range(i+1,n) if A[i,j] > 0]
    neg_edges = [(i,j) for i in range(n) for j in range(i+1,n) if A[i,j] < 0]

    nx.draw_networkx_nodes(G, pos, ax=axes[0,0], node_color='white', edgecolors='black', node_size=500)
    nx.draw_networkx_labels(G, pos, ax=axes[0,0], font_size=12)
    nx.draw_networkx_edges(G, pos, edgelist=pos_edges, ax=axes[0,0], edge_color='black', width=2.5)
    nx.draw_networkx_edges(G, pos, edgelist=neg_edges, ax=axes[0,0], edge_color='red', width=2.5, style='dashed')
    axes[0,0].set_title('Signed Graph on 5 vertices\n(black=+, red dashed=-)', fontsize=11)
    axes[0,0].axis('off')

    # Laplacian matrix at t=1
    L_t1 = LP - 1 * LN
    im = axes[0,1].imshow(L_t1, cmap='RdBu_r', aspect='equal')
    for i in range(n):
        for j in range(n):
            axes[0,1].text(j, i, f'{L_t1[i,j]:.0f}', ha='center', va='center', fontsize=10,
                          color='white' if abs(L_t1[i,j]) > 1.5 else 'black')
    axes[0,1].set_title(r'Signed Laplacian $L_+ - L_-$ at $t=1$', fontsize=11)
    plt.colorbar(im, ax=axes[0,1], shrink=0.8)

    # Eigenvalue evolution
    colors = plt.cm.viridis(np.linspace(0, 1, n))
    for i in range(n):
        axes[1,0].plot(t_vals, all_eigs[:, i], color=colors[i], linewidth=1.5)
    axes[1,0].axhline(y=0, color='red', linestyle='--', alpha=0.5, linewidth=1)
    axes[1,0].set_xlabel('$t$')
    axes[1,0].set_ylabel('Eigenvalues')
    axes[1,0].set_title(r'Eigenvalues of $L_+ - t \cdot L_-$', fontsize=11)
    axes[1,0].grid(True, alpha=0.3)

    # Inertia regions
    axes[1,1].fill_between(t_vals, 0, n_pos, color='blue', alpha=0.3, label='$n_+$')
    axes[1,1].fill_between(t_vals, n_pos, [p+z for p,z in zip(n_pos, n_zero)], color='gray', alpha=0.3, label='$n_0$')
    axes[1,1].fill_between(t_vals, [p+z for p,z in zip(n_pos, n_zero)], n, color='red', alpha=0.3, label='$n_-$')
    axes[1,1].set_xlabel('$t$')
    axes[1,1].set_ylabel('Count')
    axes[1,1].set_title(r'Inertia $(n_+, n_0, n_-)$ as $t$ varies', fontsize=11)
    axes[1,1].legend()
    axes[1,1].set_ylim(0, n)
    axes[1,1].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(os.path.join(outdir, 'laplacian_inertia_result.png'), dpi=150, bbox_inches='tight')
    plt.close()

    # Also generate a figure showing M(Gamma(t)) concept
    fig2, ax2 = plt.subplots(1, 1, figsize=(8, 5))

    # M(Gamma(t)) = (1/n) * char_poly(L_+ - t*L_-)
    # For our graph, compute the "flexibility polynomial"
    char_polys_at_zero = []
    for t in t_vals:
        L = LP - t * LN
        L = (L + L.T) / 2
        eigs = eigvalsh(L)
        # The product of nonzero eigenvalues divided by n gives M(Gamma(t))
        prod_eigs = np.prod(eigs) / n  # coefficient of t^0 in char poly / n
        char_polys_at_zero.append(prod_eigs)

    ax2.plot(t_vals, char_polys_at_zero, 'b-', linewidth=2)
    ax2.axhline(y=0, color='red', linestyle='--', alpha=0.5)
    ax2.set_xlabel('$t$')
    ax2.set_ylabel(r'$M(\Gamma(t))$')
    ax2.set_title(r'Flexibility Polynomial $M(\Gamma(t)) = \det(L_+ - tL_-)/n$', fontsize=12)
    ax2.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(os.path.join(outdir, 'flexibility_polynomial.png'), dpi=150, bbox_inches='tight')
    plt.close()

    print("[laplacian_inertia] Images generated")

###############################################################################
# Run all generators
###############################################################################
if __name__ == '__main__':
    print("Generating all visualizations...")
    generate_lambda_siep_images()
    generate_lambda_mu_images()
    generate_lambda_tau_images()
    generate_nowhere_zero_images()
    generate_lambda_ispmpg_images()
    generate_laplacian_crossings_images()
    generate_laplacian_inertia_images()
    print("All done!")
