---
aliases: [Floyd Warshall, FLOYD-WARSHALL, All-Pairs Shortest Paths, APSP, Transitive Closure, CLRS 23.2]
tags: [daa, ch23, high-yield]
---
# The Floyd-Warshall Algorithm (CLRS 23.2)
Back to [[00 Home]] · Single-source: [[Shortest Paths and Relaxation]] · Technique: [[Dynamic Programming]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Find the shortest distance between every pair of vertices, not just from one source. Negative edge weights are allowed, but negative cycles are not.
>
> **Idea.** Number the vertices 1 to n. First, find the best paths that stop at no vertex on the way, which are just the edges. Then also allow paths to pass through vertex 1. Then allow vertices 1 and 2, then 1 to 3, and so on. Each time you allow one more vertex k, every pair i, j asks one question. Is it shorter to go from i to k and then from k to j? After all n vertices are allowed, every entry is the true shortest distance.

**All-pairs** shortest paths. Negative edges are allowed but negative cycles are not. Uses an **adjacency matrix** W where $w_{ij} = 0$ if i = j, the weight if (i,j) ∈ E, and ∞ otherwise.

## How it works, step by step
1. Write $D^{(0)} = W$. Entry i, j is the weight of the edge from i to j. It is 0 when i = j and ∞ when there is no edge.
2. Write $\Pi^{(0)}$. Entry i, j is i when an edge goes from i to j, and NIL otherwise.
3. For k = 1, then 2, up to n, build $D^{(k)}$ and $\Pi^{(k)}$ from $D^{(k-1)}$ and $\Pi^{(k-1)}$. For each pair i, j, compare the old distance $d_{ij}$ with $d_{ik} + d_{kj}$. If the route through k is smaller, write it in $D^{(k)}$ and copy $\pi_{kj}$ into $\Pi^{(k)}$. Otherwise copy both entries down.
4. After round k = n, $D^{(n)}$ holds the shortest distance between every pair, and $\Pi^{(n)}$ gives the paths.

## DP on intermediate vertices
> [!tip] The recurrence in plain words
> $d_{ij}^{(k)}$ is the length of the shortest path from i to j that may pass through only vertices 1 to k on the way. The ends i and j don't count as "on the way", so they can be any vertices. $D^{(k)}$ is the n×n matrix of these values for every pair. $D^{(0)}$ allows no vertices on the way, so it holds just the edge weights. $D^{(n)}$ allows every vertex, so it holds the true distances.
>
> When you allow vertex k as well, the best path from i to j either passes through k or it doesn't.
> - If it doesn't pass through k, it only passes through vertices 1 to $k-1$. Its length is the old value $d_{ij}^{(k-1)}$.
> - If it does pass through k, it does so once, because with no negative cycles a shortest path never needs to repeat a vertex. Split the path at k. The part from i to k and the part from k to j each pass through only vertices 1 to $k-1$. Their best lengths are the old values $d_{ik}^{(k-1)}$ and $d_{kj}^{(k-1)}$.
>
> The new value is the better of the two options. That is why the update is $\min(d_{ij}, d_{ik} + d_{kj})$.

$d_{ij}^{(k)}$ = weight of a shortest i⇝j path whose **intermediate** vertices all lie in $\{1,\dots,k\}$.
$$d_{ij}^{(k)}=\begin{cases}w_{ij} & k=0\\ \min\left(d_{ij}^{(k-1)},\ d_{ik}^{(k-1)}+d_{kj}^{(k-1)}\right) & k\ge1\end{cases}$$
Either k isn't on the path, or the path splits at k into two paths whose intermediates are in {1..k−1}.

```
FLOYD-WARSHALL(W, n)
  D(0) = W
  for k = 1 to n
      let D(k) be a new n×n matrix
      for i = 1 to n
          for j = 1 to n
              d(k)[i][j] = min(d(k-1)[i][j], d(k-1)[i][k] + d(k-1)[k][j])
  return D(n)
```
**$\Theta(n^3)$ time.** Space $\Theta(n^2)$ if you update a single matrix in place (exercise 23.2-4 shows this is fine).

**Reading the pseudocode**
- `W` is the n×n edge-weight matrix described at the top. n is the number of vertices.
- `D(k)` is $D^{(k)}$, and `d(k)[i][j]` is its entry $d_{ij}^{(k)}$. Plain text cannot show the superscript.
- The k loop is outermost. Each round k builds all of D(k) from D(k-1).
- The i and j loops visit every pair. The `min` line keeps the old distance, or the route through k if that is shorter.
- `return D(n)` hands back the shortest distances for all pairs.

## Predecessor matrix Π
> [!tip] The predecessor matrix in plain words
> $\pi_{ij}$ is the vertex just before j on the best path from i to j found so far. At the start, it is i when i ≠ j and an edge goes from i to j. Otherwise it is NIL, meaning none. In round k, if the route through k wins, the new path ends with the same last step as the best path from k to j, so $\pi_{ij}$ copies $\pi_{kj}$. If the old path stays, $\pi_{ij}$ stays too.

$\pi^{(0)}_{ij}$ = NIL if i = j or $w_{ij}=\infty$, otherwise i.
$\pi^{(k)}_{ij} = \pi^{(k-1)}_{ij}$ if $d^{(k-1)}_{ij}\le d^{(k-1)}_{ik}+d^{(k-1)}_{kj}$, otherwise $\pi^{(k-1)}_{kj}$.

## Negative-cycle detection
> [!tip] The check in plain words
> $d_{ii}$ is the lighter of 0 (stay at i, using no edges) and the lightest cycle through i. With no negative cycle, that is 0. A diagonal entry below 0 therefore means the graph has a negative cycle.

There's a negative cycle iff some diagonal entry $d^{(n)}_{ii}<0$.
"For what w(x,y) is there a negative cycle?" Same trick as [[Bellman-Ford#Worksheet-style twists|Bellman-Ford]]: the lightest y⇝x path P plus w(x,y) < 0.

## Hand-computation shortcuts (saves time in the exam)
- In iteration k, **row k and column k don't change**: $d_{ik}^{(k)} = d_{ik}^{(k-1)}$ because $d_{kk}=0$. Copy them first.
- An entry can only improve if both $d_{ik}$ and $d_{kj}$ are finite. If row i has ∞ in column k, the whole row i is unchanged this round.
- **Reading a path i⇝j from Π:** write j, then j ← π_ij, and repeat until you reach i. Reverse the list. Always check by adding up the weights.
- In MCQs: one round is $\min(d_{ij}, d_{ik}+d_{kj})$. E.g. 9, 4, 3 → 7.

Prof's worksheet A4 is solved in [[WS1 Shortest Paths - Solutions#A4. Floyd-Warshall]]. Another one with negative edges is in [[Set - Shortest Paths (worksheet style)]] P4. Other APSP methods (repeated squaring, Johnson): [[APSP via Matrix Multiplication and Johnson]].

## Worked example (CLRS 5-vertex graph)
Edges: 1→2 3, 1→3 8, 1→5 −4, 2→4 1, 2→5 7, 3→2 4, 4→1 2, 4→3 −5, 5→4 6

The layout follows [[Bellman-Ford#The matrix method: d(k) and π(k)]], except that each $D^{(k)}$ and $\Pi^{(k)}$ is a full matrix with one entry per pair of vertices. Here k names a vertex, not a count of edges. In round k, vertex k may also appear in the middle of a path. Bold marks an entry that changed in that round, and each working callout shows the calculation for those entries.

**Start (k = 0): D(0) is W, Π(0) holds each edge's tail**

| $D^{(0)}$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **1** | 0 | 3 | 8 | ∞ | −4 |
| **2** | ∞ | 0 | ∞ | 1 | 7 |
| **3** | ∞ | 4 | 0 | ∞ | ∞ |
| **4** | 2 | ∞ | −5 | 0 | ∞ |
| **5** | ∞ | ∞ | ∞ | 6 | 0 |

| $\Pi^{(0)}$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **1** | NIL | 1 | 1 | NIL | 1 |
| **2** | NIL | NIL | NIL | 2 | 2 |
| **3** | NIL | 3 | NIL | NIL | NIL |
| **4** | 4 | NIL | 4 | NIL | NIL |
| **5** | NIL | NIL | NIL | 5 | NIL |

**After k = 1 (vertex 1 may be in the middle of a path)**

| $D^{(1)}$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **1** | 0 | 3 | 8 | ∞ | −4 |
| **2** | ∞ | 0 | ∞ | 1 | 7 |
| **3** | ∞ | 4 | 0 | ∞ | ∞ |
| **4** | 2 | **5** | −5 | 0 | **−2** |
| **5** | ∞ | ∞ | ∞ | 6 | 0 |

| $\Pi^{(1)}$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **1** | NIL | 1 | 1 | NIL | 1 |
| **2** | NIL | NIL | NIL | 2 | 2 |
| **3** | NIL | 3 | NIL | NIL | NIL |
| **4** | 4 | **1** | 4 | NIL | **1** |
| **5** | NIL | NIL | NIL | 5 | NIL |

> [!example]- Working for k = 1 (entries that changed)
> | Entry | Calculation | New parent |
> |---|---|---|
> | (4, 2) | d(4,2): d(4,1) + d(1,2) = 2 + 3 = 5 < ∞ | π(4,2) = π(1,2) = 1 |
> | (4, 5) | d(4,5): d(4,1) + d(1,5) = 2 + (−4) = −2 < ∞ | π(4,5) = π(1,5) = 1 |

**After k = 2 (vertex 2 may be in the middle of a path)**

| $D^{(2)}$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **1** | 0 | 3 | 8 | **4** | −4 |
| **2** | ∞ | 0 | ∞ | 1 | 7 |
| **3** | ∞ | 4 | 0 | **5** | **11** |
| **4** | 2 | 5 | −5 | 0 | −2 |
| **5** | ∞ | ∞ | ∞ | 6 | 0 |

| $\Pi^{(2)}$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **1** | NIL | 1 | 1 | **2** | 1 |
| **2** | NIL | NIL | NIL | 2 | 2 |
| **3** | NIL | 3 | NIL | **2** | **2** |
| **4** | 4 | 1 | 4 | NIL | 1 |
| **5** | NIL | NIL | NIL | 5 | NIL |

> [!example]- Working for k = 2 (entries that changed)
> | Entry | Calculation | New parent |
> |---|---|---|
> | (1, 4) | d(1,4): d(1,2) + d(2,4) = 3 + 1 = 4 < ∞ | π(1,4) = π(2,4) = 2 |
> | (3, 4) | d(3,4): d(3,2) + d(2,4) = 4 + 1 = 5 < ∞ | π(3,4) = π(2,4) = 2 |
> | (3, 5) | d(3,5): d(3,2) + d(2,5) = 4 + 7 = 11 < ∞ | π(3,5) = π(2,5) = 2 |

**After k = 3 (vertex 3 may be in the middle of a path)**

| $D^{(3)}$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **1** | 0 | 3 | 8 | 4 | −4 |
| **2** | ∞ | 0 | ∞ | 1 | 7 |
| **3** | ∞ | 4 | 0 | 5 | 11 |
| **4** | 2 | **−1** | −5 | 0 | −2 |
| **5** | ∞ | ∞ | ∞ | 6 | 0 |

| $\Pi^{(3)}$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **1** | NIL | 1 | 1 | 2 | 1 |
| **2** | NIL | NIL | NIL | 2 | 2 |
| **3** | NIL | 3 | NIL | 2 | 2 |
| **4** | 4 | **3** | 4 | NIL | 1 |
| **5** | NIL | NIL | NIL | 5 | NIL |

> [!example]- Working for k = 3 (entries that changed)
> | Entry | Calculation | New parent |
> |---|---|---|
> | (4, 2) | d(4,2): d(4,3) + d(3,2) = −5 + 4 = −1 < 5 | π(4,2) = π(3,2) = 3 |

**After k = 4 (vertex 4 may be in the middle of a path)**

| $D^{(4)}$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **1** | 0 | 3 | **−1** | 4 | −4 |
| **2** | **3** | 0 | **−4** | 1 | **−1** |
| **3** | **7** | 4 | 0 | 5 | **3** |
| **4** | 2 | −1 | −5 | 0 | −2 |
| **5** | **8** | **5** | **1** | 6 | 0 |

| $\Pi^{(4)}$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **1** | NIL | 1 | **4** | 2 | 1 |
| **2** | **4** | NIL | **4** | 2 | **1** |
| **3** | **4** | 3 | NIL | 2 | **1** |
| **4** | 4 | 3 | 4 | NIL | 1 |
| **5** | **4** | **3** | **4** | 5 | NIL |

> [!example]- Working for k = 4 (entries that changed)
> | Entry | Calculation | New parent |
> |---|---|---|
> | (1, 3) | d(1,3): d(1,4) + d(4,3) = 4 + (−5) = −1 < 8 | π(1,3) = π(4,3) = 4 |
> | (2, 1) | d(2,1): d(2,4) + d(4,1) = 1 + 2 = 3 < ∞ | π(2,1) = π(4,1) = 4 |
> | (2, 3) | d(2,3): d(2,4) + d(4,3) = 1 + (−5) = −4 < ∞ | π(2,3) = π(4,3) = 4 |
> | (2, 5) | d(2,5): d(2,4) + d(4,5) = 1 + (−2) = −1 < 7 | π(2,5) = π(4,5) = 1 |
> | (3, 1) | d(3,1): d(3,4) + d(4,1) = 5 + 2 = 7 < ∞ | π(3,1) = π(4,1) = 4 |
> | (3, 5) | d(3,5): d(3,4) + d(4,5) = 5 + (−2) = 3 < 11 | π(3,5) = π(4,5) = 1 |
> | (5, 1) | d(5,1): d(5,4) + d(4,1) = 6 + 2 = 8 < ∞ | π(5,1) = π(4,1) = 4 |
> | (5, 2) | d(5,2): d(5,4) + d(4,2) = 6 + (−1) = 5 < ∞ | π(5,2) = π(4,2) = 3 |
> | (5, 3) | d(5,3): d(5,4) + d(4,3) = 6 + (−5) = 1 < ∞ | π(5,3) = π(4,3) = 4 |

**After k = 5 (vertex 5 may be in the middle of a path)**

| $D^{(5)}$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **1** | 0 | **1** | **−3** | **2** | −4 |
| **2** | 3 | 0 | −4 | 1 | −1 |
| **3** | 7 | 4 | 0 | 5 | 3 |
| **4** | 2 | −1 | −5 | 0 | −2 |
| **5** | 8 | 5 | 1 | 6 | 0 |

| $\Pi^{(5)}$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **1** | NIL | **3** | 4 | **5** | 1 |
| **2** | 4 | NIL | 4 | 2 | 1 |
| **3** | 4 | 3 | NIL | 2 | 1 |
| **4** | 4 | 3 | 4 | NIL | 1 |
| **5** | 4 | 3 | 4 | 5 | NIL |

> [!example]- Working for k = 5 (entries that changed)
> | Entry | Calculation | New parent |
> |---|---|---|
> | (1, 2) | d(1,2): d(1,5) + d(5,2) = −4 + 5 = 1 < 3 | π(1,2) = π(5,2) = 3 |
> | (1, 3) | d(1,3): d(1,5) + d(5,3) = −4 + 1 = −3 < −1 | π(1,3) = π(5,3) = 4 |
> | (1, 4) | d(1,4): d(1,5) + d(5,4) = −4 + 6 = 2 < 4 | π(1,4) = π(5,4) = 5 |

Reading a path from $\Pi^{(5)}$, e.g. 1⇝2: π[1][2] = 3, π[1][3] = 4, π[1][4] = 5, π[1][5] = 1, so the path is 1→5→4→3→2 with weight −4+6−5+4 = 1 ✓

## Transitive closure (same section)
> [!tip] The formula in plain words
> This is the same idea with yes or no in place of distances. $t_{ij}^{(k)}$ is 1 when you can get from i to j passing through only vertices 1 to k on the way. That holds if it already held for vertices 1 to $k-1$, or if i can reach k and k can reach j. The symbol ∨ means OR, and ∧ means AND.

$t_{ij}^{(k)} = t_{ij}^{(k-1)}\lor(t_{ik}^{(k-1)}\land t_{kj}^{(k-1)})$ with $t^{(0)}_{ij}$ = 1 if i = j or (i,j) ∈ E. $\Theta(n^3)$ but uses bits/booleans, which is faster in practice.

## Compare APSP options
| Method | Time | Notes |
|---|---|---|
| Floyd-Warshall | $\Theta(V^3)$ | simple, negative edges OK |
| V × [[Dijkstra's Algorithm]] | $O(VE\lg V)$ or $O(V^2\lg V+VE)$ | non-negative weights only |
| V × [[Bellman-Ford]] | $O(V^2E)$, which is $O(V^4)$ on dense graphs | slow |
| [[APSP via Matrix Multiplication and Johnson\|Johnson's]] (23.3) | $O(V^2\lg V+VE)$ | reweighting, sparse graphs |
| [[APSP via Matrix Multiplication and Johnson\|Repeated squaring]] (23.1) | $\Theta(V^3\lg V)$ | the "slow" version is $\Theta(V^4)$ |

## 2-mark questions
> [!question]- What does $d_{ij}^{(k)}$ mean?
> The shortest i⇝j path weight using only vertices 1..k as **intermediate** vertices.

> [!question]- How does Floyd-Warshall detect a negative cycle?
> Some $d_{ii}^{(n)}<0$.

> [!question]- Why is the k loop outermost?
> $D^{(k)}$ depends on all of $D^{(k-1)}$. Putting k inside would use estimates that don't yet allow the intermediate vertices the recurrence assumes.

> [!question]- Complexity and why?
> $\Theta(n^3)$: three nested loops with $O(1)$ work each.
