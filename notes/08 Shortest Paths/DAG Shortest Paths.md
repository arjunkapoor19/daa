---
aliases: [DAG-SHORTEST-PATHS, Shortest Paths in DAG, Critical Path, PERT, CLRS 22.2]
tags: [daa, ch22]
---
# Single-Source Shortest Paths in DAGs (CLRS 22.2)
Back to [[00 Home]] · Basics: [[Shortest Paths and Relaxation]] · Needs [[Topological Sort]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Find the shortest distance from a source vertex s to every other vertex in a DAG, a directed acyclic graph, which is a directed graph with no cycles. Edge weights may be negative.
>
> **Idea.** Put the vertices in topological order, so that every edge points forward in the list. Then go through the vertices in that order and relax each vertex's outgoing edges. When you reach a vertex, every edge into it has already been relaxed, so its estimate is already final. Each edge is relaxed once, so the whole run takes time linear in the size of the graph.

## How it works, step by step
1. Sort the vertices topologically. Every edge then goes from an earlier vertex to a later one. See [[Topological Sort]].
2. Write the weight matrix W. Row u, column v holds w(u,v). Put 0 on the diagonal and ∞ where there is no edge.
3. Write $d^{(0)}$: 0 for s, ∞ for every other vertex. Write $\pi^{(0)}$: NIL everywhere.
4. Step k takes the k-th vertex u in topological order. Read row u of W and relax every edge leaving u. Write the results as row k, and copy every other entry down from row $k-1$.

After the last vertex, the last d row holds the true distance from s to every vertex. Any vertex that comes before s in the order keeps ∞, because no path from s can reach it.

## Pseudocode
In a DAG there are no cycles, so no negative cycles, and **negative edge weights are fine**. Relax the edges in topological order and every edge is relaxed exactly once.

```
DAG-SHORTEST-PATHS(G, w, s)
  topologically sort the vertices of G
  INITIALIZE-SINGLE-SOURCE(G, s)
  for each vertex u, taken in topologically sorted order
      for each vertex v in G.Adj[u]
          RELAX(u, v, w)
```
**$\Theta(V+E)$**, the fastest SSSP.

**Reading the pseudocode**
- "topologically sort" orders the vertices so that every edge goes forward. The DFS-based method in [[Topological Sort]] takes $\Theta(V+E)$.
- `INITIALIZE-SINGLE-SOURCE(G, s)` sets `v.d = ∞` and `v.π = NIL` for every vertex, then sets `s.d = 0`.
- The outer loop visits each vertex u once, in topological order.
- `G.Adj[u]` lists the vertices that u has an edge to. So the inner loop relaxes each edge leaving u.
- Each edge leaves exactly one vertex, so RELAX runs once per edge, $|E|$ times in total. SSSP stands for single-source shortest paths.

> [!tip] The proof in plain words
> Take any shortest path from s to a vertex v. Every edge points forward in the topological order, so the path's vertices appear in the order in the same sequence as on the path. The algorithm therefore relaxes the path's first edge, then its second edge, and so on. Relaxing a shortest path's edges in order makes the last vertex's estimate exact. That is the path-relaxation property from [[Shortest Paths and Relaxation]].

**Correctness (Theorem 22.5):** the vertices of any shortest path appear in topological order, so its edges are relaxed in path order. By the path-relaxation property, d is correct.

## Worked example (CLRS)
Topological order r, s, t, x, y, z. Edges: r→s 5, r→t 3, s→t 2, s→x 6, t→x 7, t→y 4, t→z 2, x→y −1, x→z 1, y→z −2. **Source s.**

Read the trace with the layout from [[Bellman-Ford#The matrix method: d(k) and π(k)]]. Step k processes the k-th vertex in topological order, named in the Vertex column. Read row u of W to relax the out-edges of u. Each working callout lists those relaxations.

Topological order: r, s, t, x, y, z

**W** (row = from, column = to)

| | r | s | t | x | y | z |
|---|---|---|---|---|---|---|
| **r** | 0 | 5 | 3 | ∞ | ∞ | ∞ |
| **s** | ∞ | 0 | 2 | 6 | ∞ | ∞ |
| **t** | ∞ | ∞ | 0 | 7 | 4 | 2 |
| **x** | ∞ | ∞ | ∞ | 0 | −1 | 1 |
| **y** | ∞ | ∞ | ∞ | ∞ | 0 | −2 |
| **z** | ∞ | ∞ | ∞ | ∞ | ∞ | 0 |

**The d rows** (bold marks a value that changed)

| | Vertex | r | s | t | x | y | z |
|---|---|---|---|---|---|---|---|
| $d^{(0)}$ |  | ∞ | 0 | ∞ | ∞ | ∞ | ∞ |
| $d^{(1)}$ | r | ∞ | 0 | ∞ | ∞ | ∞ | ∞ |
| $d^{(2)}$ | s | ∞ | 0 | **2** | **6** | ∞ | ∞ |
| $d^{(3)}$ | t | ∞ | 0 | 2 | 6 | **6** | **4** |
| $d^{(4)}$ | x | ∞ | 0 | 2 | 6 | **5** | 4 |
| $d^{(5)}$ | y | ∞ | 0 | 2 | 6 | 5 | **3** |
| $d^{(6)}$ | z | ∞ | 0 | 2 | 6 | 5 | 3 |

**The π rows**

| | Vertex | r | s | t | x | y | z |
|---|---|---|---|---|---|---|---|
| $\pi^{(0)}$ |  | NIL | NIL | NIL | NIL | NIL | NIL |
| $\pi^{(1)}$ |  | NIL | NIL | NIL | NIL | NIL | NIL |
| $\pi^{(2)}$ |  | NIL | NIL | s | s | NIL | NIL |
| $\pi^{(3)}$ |  | NIL | NIL | s | s | t | t |
| $\pi^{(4)}$ |  | NIL | NIL | s | s | x | t |
| $\pi^{(5)}$ |  | NIL | NIL | s | s | x | y |
| $\pi^{(6)}$ |  | NIL | NIL | s | s | x | y |

> [!example]- Working for step 1 (process r, d(r) = ∞)
> | Out-edge to | Relaxation |
> |---|---|
> | s | ∞ + 5 = ∞, not < 0 |
> | t | ∞ + 3 = ∞, not < ∞ |

> [!example]- Working for step 2 (process s, d(s) = 0)
> | Out-edge to | Relaxation |
> |---|---|
> | t | 0 + 2 = 2 < ∞, so d(t) = 2, π(t) = s |
> | x | 0 + 6 = 6 < ∞, so d(x) = 6, π(x) = s |

> [!example]- Working for step 3 (process t, d(t) = 2)
> | Out-edge to | Relaxation |
> |---|---|
> | x | 2 + 7 = 9, not < 6 |
> | y | 2 + 4 = 6 < ∞, so d(y) = 6, π(y) = t |
> | z | 2 + 2 = 4 < ∞, so d(z) = 4, π(z) = t |

> [!example]- Working for step 4 (process x, d(x) = 6)
> | Out-edge to | Relaxation |
> |---|---|
> | y | 6 + (−1) = 5 < 6, so d(y) = 5, π(y) = x |
> | z | 6 + 1 = 7, not < 4 |

> [!example]- Working for step 5 (process y, d(y) = 5)
> | Out-edge to | Relaxation |
> |---|---|
> | z | 5 + (−2) = 3 < 4, so d(z) = 3, π(z) = y |

> [!example]- Working for step 6 (process z, d(z) = 3)
> No out-edges to relax.

**Result, from row $d^{(6)}$: r ∞, s 0, t 2, x 6, y 5, z 3.**

> [!note] Ties
> RELAX only updates on a strict `>`. If two paths tie, π keeps the one found **first** in topological order. (Worksheet A3: F has two paths of weight 5, and π(F) stays C.)

## Application: critical path (PERT charts)
Edges are jobs with durations. The **longest** path through the DAG is the critical path. The exam wants the **change to the algorithm** stated explicitly:
1. Initialise every d to **−∞** (s.d = 0), and
2. flip RELAX to `if v.d < u.d + w(u,v)`.

Equivalently, **negate the weights** and run DAG-SP unchanged. It's still Θ(V+E). (Longest simple path is NP-hard in general graphs. It's easy here only because there are no cycles.)

Worked: [[WS1 Shortest Paths - Solutions#A3. Shortest and longest paths in a DAG]] (critical path A→B→C→D→F = 15) and [[Set - Shortest Paths (worksheet style)]] P3.

## 2-mark questions
> [!question]- Why can DAG-SP handle negative weights but Dijkstra can't?
> DAG-SP relaxes edges in topological order, so every predecessor's d is final before its out-edges are relaxed, whatever the weights. Dijkstra assumes the extracted minimum is final, which negative edges can break.

> [!question]- How do you find the longest path in a DAG?
> Negate all the weights and run DAG-SHORTEST-PATHS. $\Theta(V+E)$.
