---
aliases: [Prim, MST-PRIM, Prim MST, CLRS 21.2 Prim]
tags: [daa, ch21, high-yield]
---
# Prim's Algorithm (CLRS 21.2)
Back to [[00 Home]] · Theory: [[Minimum Spanning Tree]] · Alternative: [[Kruskal's Algorithm]] · Very similar to [[Dijkstra's Algorithm]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Find a minimum spanning tree, or MST, of a connected weighted graph whose edges have no direction. An MST is a set of edges with no cycle that links every vertex at the lowest total weight. See [[Minimum Spanning Tree]].
>
> **Idea.** Grow one tree from a start vertex r. At each step, add the cheapest edge that joins a vertex in the tree to a vertex outside it. That edge is safe by the cut property, with the tree as one group and every other vertex as the other group. A priority queue keeps, for each outside vertex, the cost of the cheapest edge that would attach it to the tree. Prim looks like Dijkstra, but it ranks a vertex by that one edge, not by its full distance from r.

## How it works, step by step
1. Write the weight matrix W. The edges have no direction, so row u, column v and row v, column u both hold w(u,v). Put 0 on the diagonal and ∞ where there is no edge.
2. Write $key^{(0)}$: 0 for the root r, ∞ for every other vertex. A vertex's key is the weight of the cheapest edge found so far from it to the tree. Write $\pi^{(0)}$: NIL everywhere. Every vertex starts in a min-priority queue Q.
3. In step k, extract the vertex u in Q with the smallest entry in $key^{(k-1)}$. u joins the tree. If u is not r, the edge from u to its parent joins the tree too.
4. Read row u of W. For each neighbour v still in Q, if W[u][v] is less than the key of v, write W[u][v] as the new key and u as the parent of v. Copy every other entry down from row $k-1$.
5. Repeat steps 3 and 4 until Q is empty. The MST is the edge from each vertex to its parent in the last π row, for every vertex except r.

## Pseudocode
Grow a **single tree** from a root r. At each step add the **lightest edge** connecting the tree to a vertex not yet in it. Uses a **min-priority queue Q** keyed on `v.key` = the weight of the lightest edge from v to the tree.

```
MST-PRIM(G, w, r)
  for each u in G.V:  u.key = ∞;  u.π = NIL
  r.key = 0
  Q = ∅
  for each u in G.V:  INSERT(Q, u)
  while Q ≠ ∅
      u = EXTRACT-MIN(Q)               // add u to the tree
      for each v in G.Adj[u]
          if v ∈ Q and w(u,v) < v.key
              v.π = u
              v.key = w(u,v)
              DECREASE-KEY(Q, v, w(u,v))
```
The MST is $\{(v, v.\pi): v\in V-\{r\}\}$.

**Reading the pseudocode**
- `u.key` is the weight of the cheapest known edge from u to the tree. ∞ means none is known yet.
- `u.π` is u's parent, the tree vertex at the other end of that edge. NIL means u has no parent yet.
- `Q` is a min-priority queue keyed on `key`. A vertex in Q is not in the tree yet.
- `EXTRACT-MIN(Q)` removes the vertex with the smallest key. That vertex joins the tree.
- `v ∈ Q` checks that v is still outside the tree. Edges back into the tree are ignored.
- `w(u,v) < v.key` asks whether the edge from u is a cheaper way to attach v. If it is, the next three lines record u as v's parent, store the new key, and move v forward in the queue with DECREASE-KEY.
- The line after the code reads the MST off the parents. It is every edge (v, v.π), for each vertex v other than r.

> [!tip] The loop invariant in plain words
> The vertices already removed from Q form the tree so far. Its edges, called A, are the edges from those vertices to their parents, leaving out r. For a vertex v still in Q that has a parent, v.key is the weight of the cheapest edge from v into the tree. So EXTRACT-MIN always picks the vertex at the end of the cheapest edge leaving the tree, and the cut property says that edge is safe.

**Loop invariant:** (1) $A=\{(v,v.\pi): v\in V-\{r\}-Q\}$; (2) the vertices already in the MST are those in $V - Q$; (3) for $v\in Q$ with $v.\pi\ne$ NIL, $v.key$ is the weight of the light edge connecting v to the tree.

## Running time
| Priority queue | EXTRACT-MIN (V times) | DECREASE-KEY (E times) | Total |
|---|---|---|---|
| Binary min-heap | $O(\lg V)$ | $O(\lg V)$ | **$O(E\lg V)$** |
| Fibonacci heap | $O(\lg V)$ amortised | $O(1)$ amortised | **$O(E + V\lg V)$** |
| Unsorted array | $O(V)$ | $O(1)$ | **$O(V^2)$**, best for dense graphs |

## Worked example (same graph as [[Kruskal's Algorithm|Kruskal]]), root a
Read the trace with the layout from [[Bellman-Ford#The matrix method: d(k) and π(k)]], with key rows in place of d rows. Step k adds the k-th vertex to the tree, named in the Extracted column. Then read row u of W. A new key is W[u][v] alone, not d(u) + W[u][v] as in Dijkstra. Ties go to the vertex that comes first alphabetically.

**W** (row = from, column = to)

| | a | b | c | d | e | f | g | h | i |
|---|---|---|---|---|---|---|---|---|---|
| **a** | 0 | 4 | ∞ | ∞ | ∞ | ∞ | ∞ | 8 | ∞ |
| **b** | 4 | 0 | 8 | ∞ | ∞ | ∞ | ∞ | 11 | ∞ |
| **c** | ∞ | 8 | 0 | 7 | ∞ | 4 | ∞ | ∞ | 2 |
| **d** | ∞ | ∞ | 7 | 0 | 9 | 14 | ∞ | ∞ | ∞ |
| **e** | ∞ | ∞ | ∞ | 9 | 0 | 10 | ∞ | ∞ | ∞ |
| **f** | ∞ | ∞ | 4 | 14 | 10 | 0 | 2 | ∞ | ∞ |
| **g** | ∞ | ∞ | ∞ | ∞ | ∞ | 2 | 0 | 1 | 6 |
| **h** | 8 | 11 | ∞ | ∞ | ∞ | ∞ | 1 | 0 | 7 |
| **i** | ∞ | ∞ | 2 | ∞ | ∞ | ∞ | 6 | 7 | 0 |

**The key rows** (bold marks a value that changed)

| | Extracted | a | b | c | d | e | f | g | h | i |
|---|---|---|---|---|---|---|---|---|---|---|
| $key^{(0)}$ |  | 0 | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ |
| $key^{(1)}$ | a | 0 | **4** | ∞ | ∞ | ∞ | ∞ | ∞ | **8** | ∞ |
| $key^{(2)}$ | b | 0 | 4 | **8** | ∞ | ∞ | ∞ | ∞ | 8 | ∞ |
| $key^{(3)}$ | c | 0 | 4 | 8 | **7** | ∞ | **4** | ∞ | 8 | **2** |
| $key^{(4)}$ | i | 0 | 4 | 8 | 7 | ∞ | 4 | **6** | **7** | 2 |
| $key^{(5)}$ | f | 0 | 4 | 8 | 7 | **10** | 4 | **2** | 7 | 2 |
| $key^{(6)}$ | g | 0 | 4 | 8 | 7 | 10 | 4 | 2 | **1** | 2 |
| $key^{(7)}$ | h | 0 | 4 | 8 | 7 | 10 | 4 | 2 | 1 | 2 |
| $key^{(8)}$ | d | 0 | 4 | 8 | 7 | **9** | 4 | 2 | 1 | 2 |
| $key^{(9)}$ | e | 0 | 4 | 8 | 7 | 9 | 4 | 2 | 1 | 2 |

**The π rows**

| | Extracted | a | b | c | d | e | f | g | h | i |
|---|---|---|---|---|---|---|---|---|---|---|
| $\pi^{(0)}$ |  | NIL | NIL | NIL | NIL | NIL | NIL | NIL | NIL | NIL |
| $\pi^{(1)}$ |  | NIL | a | NIL | NIL | NIL | NIL | NIL | a | NIL |
| $\pi^{(2)}$ |  | NIL | a | b | NIL | NIL | NIL | NIL | a | NIL |
| $\pi^{(3)}$ |  | NIL | a | b | c | NIL | c | NIL | a | c |
| $\pi^{(4)}$ |  | NIL | a | b | c | NIL | c | i | i | c |
| $\pi^{(5)}$ |  | NIL | a | b | c | f | c | f | i | c |
| $\pi^{(6)}$ |  | NIL | a | b | c | f | c | f | g | c |
| $\pi^{(7)}$ |  | NIL | a | b | c | f | c | f | g | c |
| $\pi^{(8)}$ |  | NIL | a | b | c | d | c | f | g | c |
| $\pi^{(9)}$ |  | NIL | a | b | c | d | c | f | g | c |

> [!example]- Working for step 1 (extract a, key(a) = 0)
> | Neighbour | Check |
> |---|---|
> | b | 4 < ∞, so key(b) = 4, π(b) = a |
> | h | 8 < ∞, so key(h) = 8, π(h) = a |

> [!example]- Working for step 2 (extract b, key(b) = 4)
> | Neighbour | Check |
> |---|---|
> | a | already in the tree, skip |
> | c | 8 < ∞, so key(c) = 8, π(c) = b |
> | h | 11, not < 8 |

> [!example]- Working for step 3 (extract c, key(c) = 8)
> | Neighbour | Check |
> |---|---|
> | b | already in the tree, skip |
> | d | 7 < ∞, so key(d) = 7, π(d) = c |
> | f | 4 < ∞, so key(f) = 4, π(f) = c |
> | i | 2 < ∞, so key(i) = 2, π(i) = c |

> [!example]- Working for step 4 (extract i, key(i) = 2)
> | Neighbour | Check |
> |---|---|
> | c | already in the tree, skip |
> | g | 6 < ∞, so key(g) = 6, π(g) = i |
> | h | 7 < 8, so key(h) = 7, π(h) = i |

> [!example]- Working for step 5 (extract f, key(f) = 4)
> | Neighbour | Check |
> |---|---|
> | c | already in the tree, skip |
> | d | 14, not < 7 |
> | e | 10 < ∞, so key(e) = 10, π(e) = f |
> | g | 2 < 6, so key(g) = 2, π(g) = f |

> [!example]- Working for step 6 (extract g, key(g) = 2)
> | Neighbour | Check |
> |---|---|
> | f | already in the tree, skip |
> | h | 1 < 7, so key(h) = 1, π(h) = g |
> | i | already in the tree, skip |

> [!example]- Working for step 7 (extract h, key(h) = 1)
> | Neighbour | Check |
> |---|---|
> | a | already in the tree, skip |
> | b | already in the tree, skip |
> | g | already in the tree, skip |
> | i | already in the tree, skip |

> [!example]- Working for step 8 (extract d, key(d) = 7)
> | Neighbour | Check |
> |---|---|
> | c | already in the tree, skip |
> | e | 9 < 10, so key(e) = 9, π(e) = d |
> | f | already in the tree, skip |

> [!example]- Working for step 9 (extract e, key(e) = 9)
> | Neighbour | Check |
> |---|---|
> | d | already in the tree, skip |
> | f | already in the tree, skip |

**MST edges**

- (a, b) with weight 4
- (b, c) with weight 8
- (c, d) with weight 7
- (d, e) with weight 9
- (c, f) with weight 4
- (f, g) with weight 2
- (g, h) with weight 1
- (c, i) with weight 2

Total weight = 4 + 8 + 7 + 9 + 4 + 2 + 1 + 2 = 37

This is the same total as [[Kruskal's Algorithm|Kruskal]]. Note the tie between c and h in row $key^{(2)}$. Both have key 8, c via b and h via a. c comes first alphabetically, so step 3 extracts c. Either choice works. Picking c puts (b, c) in the tree where Kruskal took (a, h).

## Prim vs Dijkstra (often asked)
They have the same structure. The only difference is the key update:
- Prim: `v.key = w(u,v)` (distance to the **tree**)
- Dijkstra: `v.d = u.d + w(u,v)` (distance from the **source**)

## 2-mark questions
> [!question]- Complexity of Prim with a binary heap? Fibonacci heap?
> $O(E\lg V)$; $O(E+V\lg V)$.

> [!question]- Difference between Prim and Kruskal?
> Prim grows one tree from a root (vertex-based, priority queue). Kruskal grows a forest by globally lightest safe edges (edge-based, union-find).

> [!question]- Does Prim work with negative edge weights?
> Yes. MST algorithms only compare edge weights. There's no path-length accumulation.
