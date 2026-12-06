---
aliases: [BFS, Breadth First Search, Breadth-first Tree, CLRS 20.2]
tags: [daa, ch20, high-yield]
---
# Breadth-First Search (CLRS 20.2)
Back to [[00 Home]] · Representations: [[Graph Representations]] · Used inside [[Edmonds-Karp]] and [[Hopcroft-Karp]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Find the fewest edges you need to get from a source vertex s to every other vertex, and a path that uses that few edges. The edges have no weights, so every edge counts as 1.
>
> **Idea.** Visit the vertices in order of distance from s. First s, then every neighbour of s, then every new vertex next to those, and so on. A first-in, first-out queue keeps that order, because vertices found earlier get processed earlier. The first time BFS reaches a vertex, it has reached it by a shortest route. So BFS records the distance then and never changes it.
>
> **Picture it.** Drop a stone in a pond at s. The ripple reaches the vertices one ring at a time. Ring k holds every vertex that is k edges from s.

## How it works, step by step
1. Write the matrix W. Every edge counts as 1, so W has 1 for each edge, 0 on the diagonal, and ∞ where there is no edge. Row u lists the neighbours of u.
2. Write $d^{(0)}$: 0 for s, ∞ for every other vertex. Write $\pi^{(0)}$: NIL everywhere. Put s in the queue.
3. In step k, take the vertex u from the front of the queue.
4. Read row u of W. For each neighbour v with d(v) = ∞, which means v is unseen, write $d^{(k)}(v) = d(u) + 1$ and $\pi^{(k)}(v) = u$, and add v to the back of the queue. A neighbour with a finite d is already seen, so skip it. Copy every other entry down from row $k-1$. u is now finished.
5. Repeat steps 3 and 4 until the queue is empty.

A vertex that never gets seen has no path from s. Its distance stays ∞.

## Pseudocode
Explores outward from a source s in "waves": all vertices at distance k are discovered before any at distance k+1. Computes $v.d$ = **shortest-path distance** (number of edges) from s, and $v.\pi$ = predecessor. The π edges form the **breadth-first tree**.

Colours: WHITE = undiscovered, GRAY = discovered (in the queue, the frontier), BLACK = finished.

```
BFS(G, s)
  for each u in G.V - {s}:  u.color = WHITE; u.d = ∞; u.π = NIL
  s.color = GRAY; s.d = 0; s.π = NIL
  Q = ∅;  ENQUEUE(Q, s)
  while Q ≠ ∅
      u = DEQUEUE(Q)
      for each v in G.Adj[u]
          if v.color == WHITE
              v.color = GRAY; v.d = u.d + 1; v.π = u
              ENQUEUE(Q, v)
      u.color = BLACK
```
**Reading the pseudocode**
- `u.color` is WHITE for unseen, GRAY for seen but still waiting in the queue, and BLACK for finished.
- `u.d` is the number of edges on the shortest path from s to u. Here d is a distance, not a DFS discovery time. BFS sets it once, when it first sees u.
- `u.π` is the vertex that discovered u. Following π from v back to s traces a shortest path in reverse.
- `G.V - {s}` means every vertex except s.
- `Q` is a first-in, first-out queue. `ENQUEUE` adds to the back, and `DEQUEUE` removes from the front.
- `if v.color == WHITE` makes sure each vertex enters the queue only once. A vertex that is already seen keeps the distance it got first.
- `u.color = BLACK` marks u as finished after BFS has checked all of u's neighbours.

**$O(V+E)$** with adjacency lists: each vertex is enqueued once ($O(V)$) and each list is scanned once ($O(E)$). With a matrix: $O(V^2)$.

## Key results
> [!tip] Why BFS gets the distances right, in plain words
> $\delta(s,v)$ is the true fewest-edges distance from s to v. Lemma 20.1 says that crossing one edge raises this distance by at most 1. Lemma 20.3 says the queue is always sorted by d, and its first and last vertices differ by at most 1. So BFS takes vertices out of the queue in order of d, smallest first. Because of that order, v is first reached from the closest vertex that has an edge to v. That vertex sits one step before v on a shortest path, so $v.d = \delta(s,v)$.

- **Lemma 20.1:** for an edge (u,v), $\delta(s,v)\le\delta(s,u)+1$.
- **Lemma 20.3:** the queue holds $\langle v_1..v_r\rangle$ with $v_r.d\le v_1.d+1$ and $v_i.d\le v_{i+1}.d$. At most two distinct d values are in the queue at once.
- **Theorem 20.5 (correctness):** at termination, $v.d = \delta(s,v)$ for all v, and following π gives a shortest path.
- PRINT-PATH(G, s, v) recurses on v.π, which is linear in the path length.
- In an undirected BFS tree, every non-tree edge (u,v) has $|u.d - v.d|\le 1$.

## Worked example (CLRS undirected graph)
Edges: r–s, r–v, s–w, w–t, w–x, t–x, t–u, u–x, u–y, x–y. Source **s**. Lists are alphabetical.

Read the trace with the layout from [[Bellman-Ford#The matrix method: d(k) and π(k)]]. Step k dequeues the k-th vertex, named in the Dequeued column, and reads its row of W from left to right. The Queue after column shows the queue at the end of that step. Each working callout lists the neighbours checked.

**W** (row = from, column = to)

| | r | s | t | u | v | w | x | y |
|---|---|---|---|---|---|---|---|---|
| **r** | 0 | 1 | ∞ | ∞ | 1 | ∞ | ∞ | ∞ |
| **s** | 1 | 0 | ∞ | ∞ | ∞ | 1 | ∞ | ∞ |
| **t** | ∞ | ∞ | 0 | 1 | ∞ | 1 | 1 | ∞ |
| **u** | ∞ | ∞ | 1 | 0 | ∞ | ∞ | 1 | 1 |
| **v** | 1 | ∞ | ∞ | ∞ | 0 | ∞ | ∞ | ∞ |
| **w** | ∞ | 1 | 1 | ∞ | ∞ | 0 | 1 | ∞ |
| **x** | ∞ | ∞ | 1 | 1 | ∞ | 1 | 0 | 1 |
| **y** | ∞ | ∞ | ∞ | 1 | ∞ | ∞ | 1 | 0 |

**The d rows** (bold marks a value that changed)

| | Dequeued | Queue after | r | s | t | u | v | w | x | y |
|---|---|---|---|---|---|---|---|---|---|---|
| $d^{(0)}$ |  | s | ∞ | 0 | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ |
| $d^{(1)}$ | s | r, w | **1** | 0 | ∞ | ∞ | ∞ | **1** | ∞ | ∞ |
| $d^{(2)}$ | r | w, v | 1 | 0 | ∞ | ∞ | **2** | 1 | ∞ | ∞ |
| $d^{(3)}$ | w | v, t, x | 1 | 0 | **2** | ∞ | 2 | 1 | **2** | ∞ |
| $d^{(4)}$ | v | t, x | 1 | 0 | 2 | ∞ | 2 | 1 | 2 | ∞ |
| $d^{(5)}$ | t | x, u | 1 | 0 | 2 | **3** | 2 | 1 | 2 | ∞ |
| $d^{(6)}$ | x | u, y | 1 | 0 | 2 | 3 | 2 | 1 | 2 | **3** |
| $d^{(7)}$ | u | y | 1 | 0 | 2 | 3 | 2 | 1 | 2 | 3 |
| $d^{(8)}$ | y | (empty) | 1 | 0 | 2 | 3 | 2 | 1 | 2 | 3 |

**The π rows**

| | Dequeued | Queue after | r | s | t | u | v | w | x | y |
|---|---|---|---|---|---|---|---|---|---|---|
| $\pi^{(0)}$ |  |  | NIL | NIL | NIL | NIL | NIL | NIL | NIL | NIL |
| $\pi^{(1)}$ |  |  | s | NIL | NIL | NIL | NIL | s | NIL | NIL |
| $\pi^{(2)}$ |  |  | s | NIL | NIL | NIL | r | s | NIL | NIL |
| $\pi^{(3)}$ |  |  | s | NIL | w | NIL | r | s | w | NIL |
| $\pi^{(4)}$ |  |  | s | NIL | w | NIL | r | s | w | NIL |
| $\pi^{(5)}$ |  |  | s | NIL | w | t | r | s | w | NIL |
| $\pi^{(6)}$ |  |  | s | NIL | w | t | r | s | w | x |
| $\pi^{(7)}$ |  |  | s | NIL | w | t | r | s | w | x |
| $\pi^{(8)}$ |  |  | s | NIL | w | t | r | s | w | x |

> [!example]- Working for step 1 (dequeue s)
> | Adjacent vertex | Check |
> |---|---|
> | r | d(r) = ∞ (WHITE), so d(r) = d(s) + 1 = 1, π(r) = s, enqueue r |
> | w | d(w) = ∞ (WHITE), so d(w) = d(s) + 1 = 1, π(w) = s, enqueue w |

> [!example]- Working for step 2 (dequeue r)
> | Adjacent vertex | Check |
> |---|---|
> | s | d(s) = 0, already discovered, skip |
> | v | d(v) = ∞ (WHITE), so d(v) = d(r) + 1 = 2, π(v) = r, enqueue v |

> [!example]- Working for step 3 (dequeue w)
> | Adjacent vertex | Check |
> |---|---|
> | s | d(s) = 0, already discovered, skip |
> | t | d(t) = ∞ (WHITE), so d(t) = d(w) + 1 = 2, π(t) = w, enqueue t |
> | x | d(x) = ∞ (WHITE), so d(x) = d(w) + 1 = 2, π(x) = w, enqueue x |

> [!example]- Working for step 4 (dequeue v)
> | Adjacent vertex | Check |
> |---|---|
> | r | d(r) = 1, already discovered, skip |

> [!example]- Working for step 5 (dequeue t)
> | Adjacent vertex | Check |
> |---|---|
> | u | d(u) = ∞ (WHITE), so d(u) = d(t) + 1 = 3, π(u) = t, enqueue u |
> | w | d(w) = 1, already discovered, skip |
> | x | d(x) = 2, already discovered, skip |

> [!example]- Working for step 6 (dequeue x)
> | Adjacent vertex | Check |
> |---|---|
> | t | d(t) = 2, already discovered, skip |
> | u | d(u) = 3, already discovered, skip |
> | w | d(w) = 1, already discovered, skip |
> | y | d(y) = ∞ (WHITE), so d(y) = d(x) + 1 = 3, π(y) = x, enqueue y |

> [!example]- Working for step 7 (dequeue u)
> | Adjacent vertex | Check |
> |---|---|
> | t | d(t) = 2, already discovered, skip |
> | x | d(x) = 2, already discovered, skip |
> | y | d(y) = 3, already discovered, skip |

> [!example]- Working for step 8 (dequeue y)
> | Adjacent vertex | Check |
> |---|---|
> | u | d(u) = 3, already discovered, skip |
> | x | d(x) = 2, already discovered, skip |

Distances, from row $d^{(8)}$: s0, r1, w1, v2, t2, x2, u3, y3. Tree, from row $\pi^{(8)}$: r←s, w←s, v←r, t←w, x←w, u←t, y←x.

## 2-mark questions
> [!question]- What is the running time of BFS and why?
> $O(V+E)$. Every vertex is enqueued and dequeued at most once, and each adjacency list is scanned once when its vertex is dequeued.

> [!question]- Why does BFS find shortest paths only in unweighted graphs?
> It counts edges. With weights, a path with more edges can be lighter. Use [[Dijkstra's Algorithm]] instead.

> [!question]- Would BFS still be correct with only two colours (no BLACK)?
> Yes. GRAY vs BLACK is only for analysis. The test is just `if v.color == WHITE` (exercise 20.2-3).

> [!question]- How do you test whether a graph is bipartite?
> BFS-colour the levels alternately, starting a new BFS from each unvisited vertex so every component is covered. The graph is bipartite iff no edge joins two vertices of the same parity of d. $O(V+E)$.
