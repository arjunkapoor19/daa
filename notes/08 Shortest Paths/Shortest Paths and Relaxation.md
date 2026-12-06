---
aliases: [Relaxation, RELAX, INITIALIZE-SINGLE-SOURCE, Single-Source Shortest Paths, SSSP, Triangle Inequality, Negative Weight Cycle, CLRS 22 intro]
tags: [daa, ch22]
---
# Single-Source Shortest Paths: Basics (CLRS Ch 22 intro)
Back to [[00 Home]] · Algorithms: [[Bellman-Ford]] · [[DAG Shortest Paths]] · [[Dijkstra's Algorithm]] · All-pairs: [[Floyd-Warshall]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** You have a directed graph with a weight on each edge, and a start vertex s called the source. The weight of a path is the sum of its edge weights. For every vertex v, find a shortest path from s to v, meaning one with the least total weight. This page sets out the two small procedures that [[Bellman-Ford]], [[DAG Shortest Paths]], and [[Dijkstra's Algorithm]] all share.
>
> **Idea.** Each vertex v keeps an estimate v.d of its distance from s. It starts at ∞ (0 for s itself), meaning no path is known yet, and it only ever goes down. Relaxing the edge from u to v asks one question. Is the best known route to u, followed by this edge, shorter than v's current estimate? If yes, lower v.d to that total and remember u as the vertex before v. The three algorithms differ only in how many times they relax each edge and in what order.

Weight of a path $w(p) = \sum w(v_{i-1},v_i)$. The **shortest-path weight** $\delta(u,v)=\min\{w(p): u\overset{p}{\leadsto}v\}$, or ∞ if there's no path.

## Facts
- **Optimal substructure (Lemma 22.1):** subpaths of shortest paths are shortest paths.
- **Negative-weight cycles:** if one is reachable from s, the shortest-path weights through it are $-\infty$ (not well defined). [[Bellman-Ford]] detects them.
- Shortest paths contain **no cycles**, so they have at most $|V|-1$ edges.
- **Variants:** single-destination (reverse the edges), single-pair (no asymptotically faster algorithm known than single-source), all-pairs.

## How it works, step by step
To initialise, INITIALIZE-SINGLE-SOURCE does two things.
1. Set every vertex's distance estimate to ∞ and its predecessor to NIL, meaning none.
2. Set the estimate of the source s to 0.

To relax the edge from u to v, RELAX does two things.
1. Add the weight of the edge to u's estimate. The total is the length of the best known route to u followed by the edge to v.
2. If that total is smaller than v's estimate, store it as v's new estimate and make u the predecessor of v. Otherwise, change nothing.

## Initialise and relax
```
INITIALIZE-SINGLE-SOURCE(G, s)
  for each v in G.V:  v.d = ∞;  v.π = NIL
  s.d = 0

RELAX(u, v, w)
  if v.d > u.d + w(u,v)
      v.d = u.d + w(u,v)
      v.π = u
```

**Reading the pseudocode**
- `v.d` is v's distance estimate. `v.π` is v's predecessor, the vertex just before v on the best path found so far.
- ∞ means no path to v is known yet. NIL means v has no predecessor yet.
- `s.d = 0` because the path from s to itself with no edges has weight 0.
- `if v.d > u.d + w(u,v)` compares v's current estimate with the route through u. `w(u,v)` is the weight of the edge from u to v. The update happens only when the route through u is strictly shorter.
- RELAX never raises v.d. So each estimate only goes down over time.
**v.d** is the shortest-path *estimate* (an upper bound on δ(s,v)).

| Algorithm | How often each edge is relaxed |
|---|---|
| [[Bellman-Ford]] | $\|V\|-1$ times |
| [[DAG Shortest Paths]] | once, in topological order |
| [[Dijkstra's Algorithm]] | once, when its tail is extracted |

## Properties of shortest paths and relaxation (CLRS 22.5)
> [!tip] The properties in plain words
> Here δ(s,v) is the true shortest distance from s to v, and v.d is the algorithm's estimate of it.
> 1. Triangle inequality. A shortest path to v is never longer than a shortest path to u followed by the edge from u to v, because that route is one of the ways to reach v.
> 2. Upper bound. The estimate v.d never drops below δ(s,v). Relaxation only lowers v.d to the weight of a real route from s, and no route beats the shortest one. Once v.d equals δ(s,v), nothing can lower it further.
> 3. No path. If no path leads from s to v, no relaxation ever gives v a finite estimate.
> 4. Convergence. Suppose a shortest path to v ends with the edge from u to v, and u's estimate is already exact. Then relaxing that edge makes v's estimate exact.
> 5. Path relaxation. Apply property 4 along a shortest path, one edge at a time, starting from s. Each relaxation makes the next vertex exact. Other relaxations in between cannot undo this, by property 2.
> 6. Predecessor subgraph. Assume no negative-weight cycle is reachable from s. Once every estimate is exact, following the π values back from any vertex v that s can reach traces a shortest path from s to v.

1. **Triangle inequality:** $\delta(s,v)\le\delta(s,u)+w(u,v)$ for every edge (u,v).
2. **Upper-bound property:** always $v.d\ge\delta(s,v)$. Once $v.d=\delta(s,v)$ it never changes.
3. **No-path property:** if there's no s⇝v path, $v.d=\delta(s,v)=\infty$ always.
4. **Convergence property:** if s⇝u→v is a shortest path and $u.d=\delta(s,u)$ before relaxing (u,v), then $v.d=\delta(s,v)$ afterwards.
5. **Path-relaxation property:** if $p=\langle v_0=s, v_1, \dots, v_k\rangle$ is a shortest path and the edges are relaxed in the order $(v_0,v_1), (v_1,v_2), \dots$ (other relaxations may be mixed in), then $v_k.d=\delta(s,v_k)$. This is the key to Bellman-Ford and DAG-SP.
6. **Predecessor-subgraph property:** once $v.d=\delta(s,v)$ for all v, the π edges form a shortest-paths tree rooted at s.

## 2-mark questions
> [!question]- Why can't shortest paths contain a positive-weight cycle? A zero-weight one?
> Removing a positive cycle gives a shorter path. A zero-weight cycle can be removed without changing the weight, so some shortest path is simple (≤ V−1 edges).

> [!question]- Does adding a constant c to every edge preserve shortest paths?
> **No.** Paths with more edges are penalised more. E.g. s→t direct with weight 3 vs s→a→t with 1+1 = 2. Add 2 to every edge: 5 vs 6, so the shortest path changes.

> [!question]- Does multiplying every edge by a constant c > 0 preserve shortest paths?
> Yes. Every path's weight scales by c, so their order is unchanged. Compare adding a constant, which does **not** preserve them (worksheet B12).

> [!question]- State the triangle inequality.
> For every edge (u,v): $\delta(s,v)\le\delta(s,u)+w(u,v)$.
