---
aliases: [Edmonds Karp, Edmonds-Karp Algorithm, EK, BFS Ford-Fulkerson]
tags: [daa, ch24, high-yield]
---
# The Edmonds-Karp Algorithm (CLRS 24.2)
Back to [[00 Home]] · Method: [[Ford-Fulkerson]] · Uses [[Breadth-First Search]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Find a maximum flow, with a running time that doesn't depend on how big the capacities are.
>
> **Idea.** Run [[Ford-Fulkerson]], but always push flow along a shortest augmenting path, the one with the fewest edges. BFS finds that path. With this rule, the BFS distance from s to each vertex in the residual network never goes down. That limits the number of pushes to $O(VE)$, whatever the capacities are.

[[Ford-Fulkerson]] where each augmenting path is a **shortest path (fewest edges)** in $G_f$, found with **BFS**.

**Running time: $O(VE^2)$**, polynomial and independent of the capacities.

## How it works, step by step
1. Set the flow on every edge to 0.
2. Build the residual network $G_f$. [[Ford-Fulkerson]] explains how.
3. Run BFS from s in $G_f$. If BFS doesn't reach t, stop. The current flow is a maximum flow.
4. Follow the BFS parents back from t to s. This gives a shortest augmenting path.
5. Find the bottleneck, the smallest residual capacity on that path.
6. Push the bottleneck amount along the path. Then go back to step 2.

## Why $O(VE^2)$

> [!tip] The running-time argument in plain words
> $\delta_f(s,v)$ is the number of edges on a shortest path from s to v in the residual network $G_f$. Every push fills at least one edge of its path to the limit. That edge is critical, and it drops out of $G_f$. The path was a shortest path, so a critical edge (u, v) leads one step further from s, from u to v. The edge can come back only after some push uses its reverse, from v to u. That push also follows a shortest path, so by then u is one step further from s than v. Distances never go down, so u's distance has grown by at least 2. When (u, v) is critical, u's distance is between 0 and $|V|-2$. So each edge is critical at most $|V|/2$ times. There are $O(E)$ possible edges, which gives $O(VE)$ pushes. Each push costs one BFS, which is $O(E)$.

- **Lemma 24.7:** for every vertex v, the BFS distance $\delta_f(s,v)$ in $G_f$ **never decreases** across augmentations.
- An edge (u,v) is **critical** on an augmenting path if its residual capacity equals the path's bottleneck. It vanishes from $G_f$ after the augmentation.
- **Theorem 24.8:** each edge can be critical at most $|V|/2$ times. Between two times as critical, $\delta_f(s,u)$ grows by ≥ 2, and it's at most |V|−2.
- So there are $O(E)$ edges × $O(V)$ times each = **$O(VE)$ augmentations**, each costing $O(E)$ for the BFS. Total **$O(VE^2)$**.

## Worked example (CLRS Fig 24.1 network)
```
s→v1 16   s→v2 13   v1→v3 12   v2→v1 4   v2→v4 14
v3→v2 9   v3→t 20   v4→v3 7    v4→t 4
```
BFS from s in $G_f$ (neighbours in the order s, v1, v2, v3, v4, t):

| # | Shortest augmenting path | Bottleneck | |f| |
|---|---|---|---|
| 1 | s → v1 → v3 → t | min(16, 12, 20) = **12** | 12 |
| 2 | s → v2 → v4 → t | min(13, 14, 4) = **4** | 16 |
| 3 | s → v2 → v4 → v3 → t | min(9, 10, 7, 8) = **7** | 23 |

After step 3, BFS from s reaches only {s, v1, v2, v4}: v1→v3 is saturated (12/12), v4→v3 is saturated (7/7), v4→t is saturated (4/4). **No augmenting path. Max flow = 23.**

**Final flow:** s→v1 12/16, s→v2 11/13, v1→v3 12/12, v2→v1 0/4, v2→v4 11/14, v3→v2 0/9, v3→t 19/20, v4→v3 7/7, v4→t 4/4.
Check conservation at v3: in 12 + 7 = 19 = out 19 ✓

**Min cut:** S = {s, v1, v2, v4}, T = {v3, t}, capacity 12 + 7 + 4 = 23 ✓ (see [[Max-Flow Min-Cut Theorem]])

> [!tip] Exam presentation
> For each iteration: draw (or tabulate) $G_f$, write the BFS path, the bottleneck, and the updated flow on each edge. At the end, show that t is unreachable and give the min cut as proof of optimality.

## 2-mark questions
> [!question]- How does Edmonds-Karp differ from generic Ford-Fulkerson?
> It always picks a shortest augmenting path (BFS, counting edges), which makes the number of augmentations $O(VE)$ regardless of capacities.

> [!question]- Complexity of Edmonds-Karp?
> $O(VE^2)$.

> [!question]- What is a critical edge?
> An edge on the augmenting path whose residual capacity equals the bottleneck. It disappears from $G_f$ after augmentation.
