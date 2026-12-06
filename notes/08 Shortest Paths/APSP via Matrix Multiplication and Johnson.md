---
aliases: [Johnson's Algorithm, Johnson, Reweighting, Repeated Squaring, FASTER-ALL-PAIRS-SHORTEST-PATHS, SLOW-ALL-PAIRS-SHORTEST-PATHS, EXTEND-SHORTEST-PATHS, CLRS 23.1, CLRS 23.3]
tags: [daa, ch23]
---
# All-Pairs Shortest Paths: Matrix Multiplication (23.1) and Johnson (23.3)
Back to [[00 Home]] · Main APSP note: [[Floyd-Warshall]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Find the shortest distance between every pair of vertices when some edge weights may be negative. This note covers two methods other than [[Floyd-Warshall]].
>
> **Idea.** The matrix multiplication method (23.1) grows paths one edge at a time. If you know the best paths with at most m edges, adding one more edge at the end gives the best paths with at most m + 1 edges. Repeated squaring goes faster. It joins two paths of at most m edges each, so m doubles at every step. Johnson's algorithm (23.3) wants to run Dijkstra from every vertex, but Dijkstra needs edge weights that are not negative. So Johnson first changes every edge weight to one that is 0 or more, in a way that keeps the same shortest paths. Then it runs Dijkstra from each vertex and converts the answers back.

> [!warning] Why this note exists
> The syllabus lists only 23.2 (Floyd-Warshall), but **the prof's worksheet has MCQs on both of these** (running times, the reweighting formula). Know the facts below. Full traces are unlikely.

## 23.1 Shortest paths by "matrix multiplication"
> [!tip] The recurrence in plain words
> $l_{ij}^{(m)}$ is the weight of the lightest path from i to j with at most m edges. $L^{(m)}$ is the n×n matrix of these values, where n is the number of vertices. With zero edges you can only stay where you are, so the value is 0 when i = j and ∞ otherwise. To allow m edges, try every possible last edge, from some vertex k to j. Take the best path from i to k with at most $m-1$ edges, add the edge weight $w_{kj}$, and keep the smallest total over all k. The edge weight $w_{jj}$ is 0, so choosing k = j keeps a path with fewer edges. That is why the definition says "at most" m. Computing this for every pair has the same shape as a matrix product, with min in place of the sum and + in place of the multiplication.

$l_{ij}^{(m)}$ = the minimum weight of an i⇝j path with **at most m edges**.
$$l_{ij}^{(0)} = \begin{cases}0 & i=j\\ \infty & i\ne j\end{cases}\qquad l_{ij}^{(m)} = \min_{1\le k\le n}\left(l_{ik}^{(m-1)} + w_{kj}\right)$$
Shortest paths have at most n−1 edges, so $L^{(n-1)} = L^{(n)} = \dots = \delta$.

**EXTEND-SHORTEST-PATHS(L, W)** computes one step in $\Theta(n^3)$. It's ordinary matrix multiplication with **(+, ·) replaced by (min, +)**.

| Method | Idea | Time |
|---|---|---|
| SLOW-ALL-PAIRS-SHORTEST-PATHS | $L^{(1)}=W$, then extend n−2 times | **Θ(n⁴)** |
| FASTER-ALL-PAIRS-SHORTEST-PATHS | **repeated squaring**: $L^{(1)}, L^{(2)}, L^{(4)}, \dots$ ($L^{(2m)} = L^{(m)}\cdot L^{(m)}$), ⌈lg(n−1)⌉ squarings | **Θ(n³ lg n)** |

Overshooting past n−1 is harmless, because the values stop changing (assuming no negative cycles).

## 23.3 Johnson's algorithm (best for sparse graphs)
**Goal:** run Dijkstra from every vertex even though there are negative edges, by **reweighting** them to be non-negative while keeping the same shortest paths.

> [!tip] Reweighting in plain words
> Give every vertex v a number h(v), its height. Change each edge weight to $\hat w(u,v) = w(u,v) + h(u) - h(v)$, read "w hat". Along a path, each vertex in the middle has its h added once and subtracted once, so it cancels. Only the two ends are left. So every path from $v_0$ to $v_k$ changes by the same amount, $h(v_0) - h(v_k)$, and the shortest one stays the shortest.
>
> Johnson sets h(v) to the shortest distance to v from a new vertex s that has a 0-weight edge to every vertex. The triangle inequality then says $h(v) \le h(u) + w(u,v)$ for every edge. Move h(v) to the other side and you get $\hat w(u,v) \ge 0$. So every new weight is 0 or more, and Dijkstra can run on the new weights.

**Reweighting:** $\hat w(u,v) = w(u,v) + h(u) - h(v)$
- **Lemma (preserves shortest paths):** for any path p from $v_0$ to $v_k$, $\hat w(p) = w(p) + h(v_0) - h(v_k)$. The h terms telescope, so every $v_0 \leadsto v_k$ path shifts by the **same** amount.
- A cycle has $\hat w(c) = w(c)$, so negative cycles stay negative.

**Choosing h:** add a new vertex s with 0-weight edges s→v to every v, run **Bellman-Ford** from s (this also detects negative cycles), and set **h(v) = δ(s, v)**.
By the triangle inequality, $h(v) \le h(u) + w(u,v)$, so $\hat w(u,v) \ge 0$ ✓

## How it works, step by step
Johnson's algorithm runs in six steps.
1. Add a new vertex s, with an edge of weight 0 from s to every vertex.
2. Run Bellman-Ford from s. If it finds a negative-weight cycle, stop and report it.
3. Set h(v) to the distance from s to v that Bellman-Ford found.
4. Reweight every edge to $\hat w(u,v) = w(u,v) + h(u) - h(v)$. Every new weight is 0 or more.
5. Run Dijkstra from each vertex u, using the new weights.
6. Undo the reweighting on each answer. The true distance from u to v is the Dijkstra distance, plus h(v), minus h(u).

## Pseudocode
```
JOHNSON(G, w)
  G' = G + new vertex s with edges (s, v), w = 0, for all v
  if BELLMAN-FORD(G', w, s) == FALSE:  report "negative-weight cycle"
  for each v:  h(v) = δ(s, v)
  for each edge (u,v):  ŵ(u,v) = w(u,v) + h(u) - h(v)
  for each vertex u:
      run DIJKSTRA(G, ŵ, u) to get δ̂(u, v) for all v
      for each v:  d[u][v] = δ̂(u, v) + h(v) - h(u)     // undo the reweighting
  return d
```

**Reading the pseudocode**
- `G'` is G plus the new vertex s and its 0-weight edges to every vertex. Only Bellman-Ford uses G'.
- `BELLMAN-FORD(G', w, s)` returns FALSE when a negative-weight cycle is reachable from s. Every vertex is reachable from s, so this catches any negative cycle in G.
- `h(v) = δ(s, v)` stores the Bellman-Ford distances. δ(s,v) is the true shortest distance from s to v. Each h(v) is 0 or less, because the direct edge from s already gives 0.
- `ŵ(u,v)` is the reweighted edge weight. It is never negative.
- `DIJKSTRA(G, ŵ, u)` runs on the original graph G with the new weights. `δ̂(u, v)`, read "delta hat", is the shortest distance from u to v under ŵ.
- The last line turns δ̂ back into the true distance and stores it in the result matrix `d`.

| Dijkstra's priority queue | Johnson's total time |
|---|---|
| Fibonacci heap | **O(V² lg V + VE)** |
| Binary heap | O(VE lg V) |

The Bellman-Ford step costs O(VE), which these bounds absorb. For sparse graphs this beats Floyd-Warshall's Θ(V³).

### Tiny example
Edges: 1→2 −2, 2→3 3, 1→3 2, 3→1 4.
- h (Bellman-Ford from s): h(1) = 0, h(2) = −2, h(3) = 0
- $\hat w$: (1,2) = −2 + 0 + 2 = **0**, (2,3) = 3 − 2 − 0 = **1**, (1,3) = **2**, (3,1) = **4**. All are ≥ 0 ✓
- Dijkstra from 1 with $\hat w$: $\hat\delta(1,3) = \min(2, 0+1) = 1$, so $\delta(1,3) = 1 + h(3) - h(1) = 1$ ✓ (1→2→3 = −2 + 3)

## Compare all APSP methods (MCQ favourite)
| Method | Time | Negative edges? |
|---|---|---|
| Slow matrix multiplication | Θ(V⁴) | yes |
| Repeated squaring | Θ(V³ lg V) | yes |
| [[Floyd-Warshall]] | Θ(V³) time, Θ(V²) space in place | yes |
| Johnson (Fibonacci heap) | O(V² lg V + VE) | yes |
| V × [[Dijkstra's Algorithm\|Dijkstra]] | O(V² lg V + VE) | **no** |
| V × [[Bellman-Ford]] | O(V²E) | yes |

## 2-mark questions
> [!question]- Write Johnson's reweighting formula and explain why it preserves shortest paths.
> $\hat w(u,v)=w(u,v)+h(u)-h(v)$. Along any path the intermediate h terms cancel: $\hat w(p)=w(p)+h(v_0)-h(v_k)$. Every path between the same endpoints shifts by the same constant, so the order of the paths is unchanged.

> [!question]- Why is $\hat w(u,v) \ge 0$?
> h(v) = δ(s,v) satisfies the triangle inequality, h(v) ≤ h(u) + w(u,v).

> [!question]- Why does Johnson call Bellman-Ford and not Dijkstra to compute h?
> The original weights may be negative. Bellman-Ford handles them and also detects negative cycles.

> [!question]- How many matrix "squarings" does FASTER-ALL-PAIRS-SHORTEST-PATHS do?
> ⌈lg(n−1)⌉, each Θ(n³), so Θ(n³ lg n) in total.
