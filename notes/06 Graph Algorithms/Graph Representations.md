---
aliases: [Adjacency List, Adjacency Matrix, Graph Representation, CLRS 20.1]
tags: [daa, ch20]
---
# Representations of Graphs (CLRS 20.1)
Back to [[00 Home]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** A program needs to store a graph so that algorithms can walk its edges. The two standard ways are an adjacency list and an adjacency matrix.
>
> **Idea.** An adjacency list gives each vertex a list of the vertices it has an edge to. It uses space only for edges that exist, so it suits graphs with few edges. An adjacency matrix is a table with |V| rows and |V| columns. Row u, column v holds 1 when the edge (u,v) exists and 0 when it doesn't. The matrix answers "is there an edge from u to v?" in one step, but it always uses $|V|^2$ cells, even when most of them are 0.

$G=(V,E)$. **Sparse:** $|E| \ll |V|^2$. **Dense:** $|E|$ close to $|V|^2$.

> [!tip] Reading the table in plain words
> A sparse graph has far fewer than $|V|^2$ edges, and $\ll$ means "much less than". A dense graph has close to $|V|^2$ edges. $\deg u$, the degree of u, is the number of entries in u's adjacency list. That is the number of edges leaving u in a directed graph, or touching u in an undirected graph. To check for edge (u,v) with lists, you may have to scan all of u's list, so it takes $O(\deg u)$. With a matrix you read one cell. To list u's neighbours with a matrix, you must read u's whole row of |V| cells, even if u has one neighbour. To visit every edge, you read every list once, which is $\Theta(V+E)$, or every cell of the matrix, which is $\Theta(V^2)$.

| | Adjacency list | Adjacency matrix |
|---|---|---|
| Space | $\Theta(V+E)$ | $\Theta(V^2)$ |
| Is (u,v) an edge? | $O(\deg u)$ | $\Theta(1)$ |
| List all neighbours of u | $\Theta(\deg u)$ | $\Theta(V)$ |
| Visit all edges | $\Theta(V+E)$ | $\Theta(V^2)$ |
| Best for | sparse graphs (default in CLRS) | dense graphs, quick edge lookup, [[Floyd-Warshall]] |
| Weighted | store w(u,v) with v in u's list | store weight instead of 1 (∞/NIL for no edge) |

- **Directed:** the sum of list lengths is $|E|$. **Undirected:** $2|E|$ (each edge appears twice).
- The matrix of an undirected graph is **symmetric** ($A = A^T$), so you can store only the upper triangle.
- Unweighted matrix entries are 0/1, so you can pack them into bits.

## Useful terms
- **Transpose** $G^T$: reverse every edge. Computing it with adjacency lists takes $O(V+E)$. Used in [[Strongly Connected Components]].
- **Out-degree / in-degree:** computing all of them from adjacency lists takes $\Theta(V+E)$.
- **Square** $G^2$: (u,w) is an edge if G has a path from u to w with **at most** two edges: either the edge u→w itself or a path u→v→w.
- **Universal sink** (in-degree V−1, out-degree 0): with a matrix you can find it in $O(V)$ (exercise 20.1-6).

## 2-mark questions
> [!question]- Which representation for a sparse graph and why?
> Adjacency list: $\Theta(V+E)$ space vs $\Theta(V^2)$ for a matrix.

> [!question]- How long does computing $G^T$ take?
> $O(V+E)$ with adjacency lists, $O(V^2)$ with a matrix (transpose it).

> [!question]- Sum of adjacency-list lengths for directed and undirected graphs?
> Directed: $|E|$. Undirected: $2|E|$.
