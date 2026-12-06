---
aliases: [Ford Fulkerson, FORD-FULKERSON, Ford-Fulkerson Method, Residual Network, Residual Capacity, Augmenting Path, Augmentation, CLRS 24.2]
tags: [daa, ch24, high-yield]
---
# The Ford-Fulkerson Method (CLRS 24.2)
Back to [[00 Home]] · Setup: [[Flow Networks]] · Optimality: [[Max-Flow Min-Cut Theorem]] · BFS version: [[Edmonds-Karp]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Find a maximum flow from s to t in a flow network. [[Flow Networks]] gives the rules a flow must follow.
>
> **Idea.** Start with no flow at all. Look for a route from s to t that can still take more flow. Push as much as the route allows, then look again. Stop when no such route is left. You search for routes in the residual network, which also lets you take back flow you sent earlier. Without that option, an early bad choice could leave you stuck below the maximum.

**Idea:** start with zero flow. While there's an **augmenting path** in the **residual network**, push more flow along it.

## Residual network $G_f$

> [!tip] The residual network in plain words
> The residual network $G_f$ shows what you can still change about the current flow f. It has the same vertices as G. Each original edge (u, v) can give it two edges.
> - A forward edge from u to v, if (u, v) still has room. Its residual capacity is the room left, $c(u,v)-f(u,v)$.
> - A reverse edge from v to u, if (u, v) carries some flow. Its residual capacity is $f(u,v)$, the flow you could take back.
>
> $c_f(u,v)$ is the residual capacity from u to v. $G_f$ leaves out every pair whose residual capacity is 0. $E_f$ is the set of edges that remain.
>
> Pushing flow along the reverse edge from v to u doesn't send anything backwards through a pipe. It lowers the flow on (u, v). That undoes part of an earlier choice. In effect, the flow that used to reach u and cross to v now leaves u along the new path. The new flow that reaches v takes over the old route from v onwards. The small example below shows this.

**Residual capacity:**
$$c_f(u,v)=\begin{cases}c(u,v)-f(u,v) & (u,v)\in E \quad\text{(forward: room left)}\\ f(v,u) & (v,u)\in E\quad\text{(backward: flow you can cancel)}\\ 0 & \text{otherwise}\end{cases}$$
$G_f = (V, E_f)$ with $E_f=\{(u,v): c_f(u,v)>0\}$, and $|E_f|\le2|E|$.

**Backward edges are the key idea.** They let the algorithm *undo* earlier bad choices.

> [!tip] Augmentation in plain words
> f' is a flow inside the residual network. $f\uparrow f'$ ("f augmented by f'") applies it to the real network. Flow that f' sends along the forward edge from u to v adds to the flow on (u, v). Flow that f' sends along the reverse edge from v to u subtracts from the flow on (u, v). Lemma 24.1 says the result is still a valid flow, and its value is $|f|+|f'|$, the two values added together.

**Augmentation:** for a flow f' in $G_f$, $(f\uparrow f')(u,v) = f(u,v)+f'(u,v)-f'(v,u)$ for $(u,v)\in E$.
**Lemma 24.1:** $f\uparrow f'$ is a flow in G with value $|f|+|f'|$.

## Augmenting path
A **simple path s⇝t in $G_f$**. Its **residual capacity** (bottleneck) is $c_f(p) = \min\{c_f(u,v): (u,v)\in p\}$. Pushing $c_f(p)$ along p increases |f| by $c_f(p)$ (Corollary 24.3).

## How it works, step by step
1. Set the flow on every edge to 0.
2. Build the residual network $G_f$ for the current flow.
3. Look for any path from s to t in $G_f$. This path is an augmenting path. If no such path exists, stop. The current flow is a maximum flow.
4. Find the smallest residual capacity on the path. This is the bottleneck, $c_f(p)$. The path can't carry more than that.
5. Push the bottleneck amount along the path. On a forward edge, add it to the edge's flow. On a reverse edge, subtract it from the flow on the original edge.
6. Go back to step 2.

With integer capacities, each push raises the flow value by at least 1, so the loop ends.

## Pseudocode

```
FORD-FULKERSON(G, s, t)
  for each edge (u,v) in G.E:  (u,v).f = 0
  while there exists a path p from s to t in the residual network G_f
      c_f(p) = min{ c_f(u,v) : (u,v) is in p }
      for each edge (u,v) in p
          if (u,v) ∈ G.E
              (u,v).f = (u,v).f + c_f(p)        // forward: push
          else
              (v,u).f = (v,u).f - c_f(p)        // backward: cancel
  return f
```

**Reading the pseudocode**
- `(u,v).f` is the flow on edge (u, v). The first loop sets every edge's flow to 0.
- The `while` condition finds an augmenting path p in $G_f$. The pseudocode doesn't say how. Any search works, such as DFS or BFS. [[Edmonds-Karp]] uses BFS.
- `c_f(p)` is the bottleneck, the smallest residual capacity of any edge on p.
- `if (u,v) ∈ G.E` asks whether the path edge is an original edge. If it is, it's a forward edge, and its flow goes up by `c_f(p)`.
- Otherwise (u, v) is a reverse edge, and (v, u) is the original edge. The flow on (v, u) goes down by `c_f(p)`. This cancels flow sent earlier.
- $G_f$ changes after every push, so each new search uses the updated residual network.

## Running time
- **Integer capacities:** each augmentation adds ≥ 1, so at most $|f^*|$ iterations, each $O(E)$ (find a path with DFS or BFS). **$O(E\,|f^*|)$**, which is pseudo-polynomial.
- **Irrational capacities:** it may never terminate, and may even converge to a non-maximum value.
- **Bad example:** s→u, s→v, u→t, v→t all with capacity 1,000,000 and u→v with capacity 1. If the paths alternate through u→v and its back edge, it takes **2,000,000** augmentations instead of 2. [[Edmonds-Karp]] fixes this by using BFS.

## Small example showing a backward edge
Edges: s→a 1, s→b 1, a→b 1, a→t 1, b→t 1.
1. Path s→a→b→t, bottleneck 1. Now $G_f$ has back edge b→a.
2. Path s→**b→a**→t uses the backward edge: it cancels the flow on a→b.

Max flow = 2 (s→a→t and s→b→t).

## 2-mark questions
> [!question]- Define residual capacity.
> $c_f(u,v)=c(u,v)-f(u,v)$ for an original edge; $f(v,u)$ for the reverse of an original edge; 0 otherwise.

> [!question]- Why are backward edges needed in the residual network?
> To cancel flow sent earlier along a bad path. Without them a greedy choice could get stuck below the maximum.

> [!question]- Complexity of Ford-Fulkerson with integer capacities? Why isn't it polynomial?
> $O(E|f^*|)$. $|f^*|$ can be exponential in the input size (capacities are written in binary).

> [!question]- When does Ford-Fulkerson terminate, and is the result optimal?
> When $G_f$ has no augmenting path. By the [[Max-Flow Min-Cut Theorem]] the flow is then maximum.
