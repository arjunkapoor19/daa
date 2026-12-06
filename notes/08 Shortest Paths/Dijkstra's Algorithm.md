---
aliases: [Dijkstra, DIJKSTRA, Dijkstra Algorithm, CLRS 22.3]
tags: [daa, ch22, high-yield]
---
# Dijkstra's Algorithm (CLRS 22.3)
Back to [[00 Home]] · Basics: [[Shortest Paths and Relaxation]] · Sibling: [[Prim's Algorithm]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Find the shortest distance from one start vertex s to every other vertex. No edge weight may be negative.
>
> **Idea.** Grow a set of "finished" vertices outward from s, closest first. At each step, pick the unfinished vertex with the smallest distance found so far. Its distance is final, because any other route to it would pass through a vertex that is already at least as far away. Then use its edges to improve the distances of its neighbours.
>
> **Picture it.** Pour water in at s. The water reaches vertices in order of distance. Dijkstra simulates that order.

## How it works, step by step
1. Write the weight matrix W. Row u, column v holds w(u,v). Put 0 on the diagonal and ∞ where there is no edge.
2. Write $d^{(0)}$: 0 for s, ∞ for every other vertex. Write $\pi^{(0)}$: NIL everywhere. Every vertex starts in a priority queue Q.
3. In step k, extract the vertex u in Q with the smallest entry in $d^{(k-1)}$. Its distance is now final.
4. Read row u of W. For each finite entry w(u,v), check whether $d^{(k-1)}(u) + w(u,v)$ is smaller than $d^{(k-1)}(v)$. If it is, write the sum as $d^{(k)}(v)$ and u as $\pi^{(k)}(v)$. This check is called **relaxing** the edge. Copy every other entry down from row $k-1$.
5. Repeat steps 3 and 4 until Q is empty. The last d row holds the distances, and the last π row holds the parents.

Each vertex leaves Q once, and each edge is relaxed once, when its starting vertex leaves Q.

## Pseudocode
Single-source shortest paths for **non-negative edge weights**. A greedy algorithm: it keeps a set S of vertices whose final shortest-path weights are known, repeatedly extracts the vertex $u\notin S$ with minimum d, adds it to S, and relaxes its out-edges.

```
DIJKSTRA(G, w, s)
  INITIALIZE-SINGLE-SOURCE(G, s)
  S = ∅
  Q = ∅
  for each vertex u in G.V:  INSERT(Q, u)
  while Q ≠ ∅
      u = EXTRACT-MIN(Q)
      S = S ∪ {u}
      for each vertex v in G.Adj[u]
          RELAX(u, v, w)            // with DECREASE-KEY if v.d changes
```

**Reading the pseudocode**
- `INITIALIZE-SINGLE-SOURCE(G, s)` sets `v.d = ∞` and `v.π = NIL` for every vertex, then sets `s.d = 0`.
- `S` holds the finished vertices. It starts empty.
- `Q` is a min-priority queue keyed on `v.d`. Every vertex goes in at the start.
- `EXTRACT-MIN(Q)` removes the vertex with the smallest d. That vertex joins S.
- `RELAX(u, v, w)` runs once for each edge leaving u. If v's distance drops, the queue must move v forward, which is a DECREASE-KEY.

## Running time
| Min-priority queue | Total |
|---|---|
| Array (index by vertex) | $O(V^2 + E) = O(V^2)$, good for dense graphs |
| Binary min-heap | $O((V+E)\lg V)$, which is $O(E\lg V)$ if all vertices are reachable |
| Fibonacci heap | $O(V\lg V + E)$ |

**Operation counts (MCQ favourite):** INSERT |V| times, EXTRACT-MIN **|V|** times, DECREASE-KEY at most **|E|** times (each edge is relaxed exactly once and causes at most one DECREASE-KEY). Total = $V\cdot T_{insert} + V\cdot T_{extract} + E\cdot T_{decrease}$.

Other quick facts:
- With all weights equal (say 1), the vertices are finalised in BFS distance order.
- Multiplying every weight by c > 0 doesn't change the shortest paths. **Adding** c can.

## Correctness (Theorem 22.6)
> [!tip] The proof in plain words
> When Dijkstra picks u, every other route to u must leave the finished set somewhere, at some vertex y. Reaching y already costs at least u.d, because u had the smallest distance in the queue. The rest of the route from y to u adds a non-negative amount. So no other route beats u.d. A negative edge breaks this, because the rest of the route could subtract.

**Invariant:** at the start of each iteration, $v.d=\delta(s,v)$ for all $v\in S$.

*Proof idea:* suppose u is the first vertex added to S with $u.d\ne\delta(s,u)$. Take a shortest path s⇝u, and let y be the first vertex on it not in S, with predecessor x ∈ S. x.d was correct when x was added, so (x,y) was relaxed and $y.d=\delta(s,y)$ by convergence. Since weights are non-negative, $\delta(s,y)\le\delta(s,u)$, so $y.d=\delta(s,y)\le\delta(s,u)\le u.d$. But u was the minimum, so $u.d\le y.d$. Hence equality: $u.d = \delta(s,u)$, a contradiction. **The step $\delta(s,y)\le\delta(s,u)$ is where non-negative weights are needed.**

## Worked example (CLRS), source s
Edges: s→t 10, s→y 5, t→x 1, t→y 2, x→z 4, y→t 3, y→x 9, y→z 2, z→s 7, z→x 6

Read the trace with the layout from [[Bellman-Ford#The matrix method: d(k) and π(k)]]. Step k extracts one vertex, the one still in Q with the smallest entry in row $k-1$, and the Extracted column names it. Then read row u of W to relax the out-edges of u. Each working callout lists those relaxations.

**W** (row = from, column = to)

| | s | t | x | y | z |
|---|---|---|---|---|---|
| **s** | 0 | 10 | ∞ | 5 | ∞ |
| **t** | ∞ | 0 | 1 | 2 | ∞ |
| **x** | ∞ | ∞ | 0 | ∞ | 4 |
| **y** | ∞ | 3 | 9 | 0 | 2 |
| **z** | 7 | ∞ | 6 | ∞ | 0 |

**The d rows** (bold marks a value that changed)

| | Extracted | s | t | x | y | z |
|---|---|---|---|---|---|---|
| $d^{(0)}$ |  | 0 | ∞ | ∞ | ∞ | ∞ |
| $d^{(1)}$ | s | 0 | **10** | ∞ | **5** | ∞ |
| $d^{(2)}$ | y | 0 | **8** | **14** | 5 | **7** |
| $d^{(3)}$ | z | 0 | 8 | **13** | 5 | 7 |
| $d^{(4)}$ | t | 0 | 8 | **9** | 5 | 7 |
| $d^{(5)}$ | x | 0 | 8 | 9 | 5 | 7 |

**The π rows**

| | Extracted | s | t | x | y | z |
|---|---|---|---|---|---|---|
| $\pi^{(0)}$ |  | NIL | NIL | NIL | NIL | NIL |
| $\pi^{(1)}$ |  | NIL | s | NIL | s | NIL |
| $\pi^{(2)}$ |  | NIL | y | y | s | y |
| $\pi^{(3)}$ |  | NIL | y | z | s | y |
| $\pi^{(4)}$ |  | NIL | y | t | s | y |
| $\pi^{(5)}$ |  | NIL | y | t | s | y |

> [!example]- Working for step 1 (extract s, d(s) = 0)
> | Out-edge to | Relaxation |
> |---|---|
> | t | 0 + 10 = 10 < ∞, so d(t) = 10, π(t) = s |
> | y | 0 + 5 = 5 < ∞, so d(y) = 5, π(y) = s |

> [!example]- Working for step 2 (extract y, d(y) = 5)
> | Out-edge to | Relaxation |
> |---|---|
> | t | 5 + 3 = 8 < 10, so d(t) = 8, π(t) = y |
> | x | 5 + 9 = 14 < ∞, so d(x) = 14, π(x) = y |
> | z | 5 + 2 = 7 < ∞, so d(z) = 7, π(z) = y |

> [!example]- Working for step 3 (extract z, d(z) = 7)
> | Out-edge to | Relaxation |
> |---|---|
> | s | 7 + 7 = 14, not < 0 |
> | x | 7 + 6 = 13 < 14, so d(x) = 13, π(x) = z |

> [!example]- Working for step 4 (extract t, d(t) = 8)
> | Out-edge to | Relaxation |
> |---|---|
> | x | 8 + 1 = 9 < 13, so d(x) = 9, π(x) = t |
> | y | 8 + 2 = 10, not < 5 |

> [!example]- Working for step 5 (extract x, d(x) = 9)
> | Out-edge to | Relaxation |
> |---|---|
> | z | 9 + 4 = 13, not < 7 |

**Final, from row $d^{(5)}$: s 0, t 8, x 9, y 5, z 7.** Parents from row $\pi^{(5)}$: y←s, z←y, t←y, x←t.

## Negative edge counterexample (be ready to draw)
Prof's worksheet asks for exactly this: "a graph with **at most 4 vertices**, one negative edge, no negative cycle, on which Dijkstra gives a wrong d. Trace it." The example below fits. A fully worked version is in [[WS1 Shortest Paths - Solutions#A1. Dijkstra's algorithm]], and a larger one in [[Set - Shortest Paths (worksheet style)]].

Edges: s→a 2, s→b 4, b→a −3, a→c 1. The trace reads the same way as the worked example above.

**W** (row = from, column = to)

| | s | a | b | c |
|---|---|---|---|---|
| **s** | 0 | 2 | 4 | ∞ |
| **a** | ∞ | 0 | ∞ | 1 |
| **b** | ∞ | −3 | 0 | ∞ |
| **c** | ∞ | ∞ | ∞ | 0 |

**The d rows** (bold marks a value that changed)

| | Extracted | s | a | b | c |
|---|---|---|---|---|---|
| $d^{(0)}$ |  | 0 | ∞ | ∞ | ∞ |
| $d^{(1)}$ | s | 0 | **2** | **4** | ∞ |
| $d^{(2)}$ | a | 0 | 2 | 4 | **3** |
| $d^{(3)}$ | c | 0 | 2 | 4 | 3 |
| $d^{(4)}$ | b | 0 | **1** | 4 | 3 |

**The π rows**

| | Extracted | s | a | b | c |
|---|---|---|---|---|---|
| $\pi^{(0)}$ |  | NIL | NIL | NIL | NIL |
| $\pi^{(1)}$ |  | NIL | s | s | NIL |
| $\pi^{(2)}$ |  | NIL | s | s | a |
| $\pi^{(3)}$ |  | NIL | s | s | a |
| $\pi^{(4)}$ |  | NIL | b | s | a |

> [!example]- Working for step 1 (extract s, d(s) = 0)
> | Out-edge to | Relaxation |
> |---|---|
> | a | 0 + 2 = 2 < ∞, so d(a) = 2, π(a) = s |
> | b | 0 + 4 = 4 < ∞, so d(b) = 4, π(b) = s |

> [!example]- Working for step 2 (extract a, d(a) = 2)
> | Out-edge to | Relaxation |
> |---|---|
> | c | 2 + 1 = 3 < ∞, so d(c) = 3, π(c) = a |

> [!example]- Working for step 3 (extract c, d(c) = 3)
> No out-edges to relax.

> [!example]- Working for step 4 (extract b, d(b) = 4)
> | Out-edge to | Relaxation |
> |---|---|
> | a | 4 + (−3) = 1 < 2, so d(a) = 1, π(a) = b |

In step 4, extracting b relaxes b→a, so a drops to 1 in row $d^{(4)}$. But the out-edge (a,c) of a was relaxed back in step 2 and is never relaxed again, so c keeps 3.

Result: **row $d^{(4)}$ has c = 3, but the true δ(s,c) = 4 − 3 + 1 = 2.** Wrong answer. (A 3-vertex example where only a.d is wrong fails to show the bug, because RELAX(b, a) quietly fixes a.d. You need a vertex *after* a.)

(With negative edges but no negative cycles, use [[Bellman-Ford]]. In a DAG, use [[DAG Shortest Paths]].)

## 2-mark questions
> [!question]- Why does Dijkstra fail with negative edges?
> Once a vertex is extracted its d is treated as final. A negative edge found later could give a shorter path to an already-finalised vertex (see the counterexample).

> [!question]- What is the complexity with a binary heap?
> $O((V+E)\lg V)$: V EXTRACT-MINs and up to E DECREASE-KEYs, each $O(\lg V)$.

> [!question]- Is Dijkstra greedy or DP?
> Greedy: it always picks the closest unfinalised vertex. (It also relies on optimal substructure.)

> [!question]- How many times is each edge relaxed in Dijkstra?
> Exactly once, when its tail u is extracted.
