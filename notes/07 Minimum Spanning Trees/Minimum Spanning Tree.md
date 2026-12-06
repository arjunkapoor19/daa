---
aliases: [MST, Minimum Spanning Trees, Generic MST, Cut Property, Safe Edge, Light Edge, GENERIC-MST, CLRS 21.1]
tags: [daa, ch21, high-yield]
---
# Growing a Minimum Spanning Tree (CLRS 21.1)
Back to [[00 Home]] · Algorithms: [[Kruskal's Algorithm]] · [[Prim's Algorithm]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** You have a connected graph. Its edges have weights and no direction. Pick a set of edges that links every vertex, contains no cycle, and has the lowest possible total weight. That set is a minimum spanning tree, or MST.
>
> **Idea.** Build the MST one edge at a time, and only ever add an edge that cannot lead you wrong. The cut property tells you which edges are safe. Split the vertices into two groups so that no edge you already chose joins the two groups. The cheapest edge between the groups is always safe to add. [[Kruskal's Algorithm]] and [[Prim's Algorithm]] are two ways of choosing the split.
>
> **Picture it.** Each edge is a road you could build between two towns, and its weight is the cost. You want every town reachable from every other at the lowest total cost.

Given a connected, undirected, weighted graph $G=(V,E)$, a **minimum spanning tree** is an acyclic subset $T\subseteq E$ connecting all vertices with minimum total weight $w(T)=\sum_{(u,v)\in T}w(u,v)$. It has exactly $|V|-1$ edges.

## How it works, step by step
1. Start with an empty set of chosen edges, called A.
2. Find an edge that is safe for A. Safe means that A plus this edge still fits inside some MST.
3. Add that edge to A.
4. Repeat steps 2 and 3 until A connects every vertex. A then has $|V|-1$ edges, where $|V|$ is the number of vertices, and A is an MST.

## Generic method
```
GENERIC-MST(G, w)
  A = ∅
  while A does not form a spanning tree
      find an edge (u,v) that is SAFE for A
      A = A ∪ {(u,v)}
  return A
```

**Reading the pseudocode**
- `A` is the set of edges chosen so far. `∅` is the empty set, so A starts with no edges.
- `while A does not form a spanning tree` keeps going until A links every vertex.
- `SAFE for A` means that A with the edge (u,v) added is still part of some MST. The generic method doesn't say how to find such an edge. The cut property below gives the rule, and Kruskal and Prim each apply it differently.
- `A = A ∪ {(u,v)}` adds the edge (u,v) to A.
- The loop invariant below says A always stays inside some MST. A spanning tree inside an MST has the same $|V|-1$ edges as that MST, so the final A is an MST.
**Loop invariant:** before each iteration, A is a subset of some MST. An edge is **safe** if adding it keeps the invariant true.

## Definitions
- **Cut** $(S, V-S)$: a partition of V.
- An edge **crosses** the cut if one endpoint is in S and the other in V−S.
- A cut **respects** A if no edge of A crosses it.
- A **light edge** crossing a cut is one with minimum weight among the crossing edges. Ties mean there can be several.

> [!tip] The cut property in plain words
> Split the vertices into two groups, any way you like, as long as no edge in A joins the two groups. Some edges of the graph do join the two groups. Take the cheapest of them. You can always add it to A and still be on the way to an MST.
>
> Here is why. Take an MST T that contains A. If T already uses your cheap edge, you are done. If not, add the cheap edge to T. That makes a cycle. The cycle goes between the two groups once on the cheap edge, so it must come back across on some other edge of T. That other edge is not in A, because no edge of A joins the groups. Remove it. You get a spanning tree again. It weighs no more than T, because the cheap edge was the cheapest one between the groups. So the new tree is also an MST, and it contains A and the cheap edge.
>
> Corollary 21.2 is the same rule with one group chosen as a single connected piece of A. The cheapest edge leaving that piece is safe.

> [!important] Theorem 21.1 (the cut property)
> Let A be a subset of some MST, $(S,V-S)$ any cut that **respects** A, and (u,v) a **light edge** crossing it. Then (u,v) is **safe** for A.
>
> *Proof sketch (cut-and-paste):* let T be an MST containing A. If (u,v) ∉ T, the path p from u to v in T must cross the cut at some edge (x,y). (x,y) ∉ A because the cut respects A. Let $T' = T-\{(x,y)\}\cup\{(u,v)\}$. T' is a spanning tree and $w(u,v)\le w(x,y)$, so $w(T')\le w(T)$ and T' is also an MST. $A\cup\{(u,v)\}\subseteq T'$. ∎

**Corollary 21.2:** if C is a connected component (tree) in the forest $G_A=(V,A)$ and (u,v) is a light edge connecting C to another component, then (u,v) is safe.
- [[Kruskal's Algorithm]]: A is a forest. Add the lightest edge connecting two different trees.
- [[Prim's Algorithm]]: A is a single tree. Add the lightest edge leaving it.

## Other properties (2-mark favourites)
- **Uniqueness:** if all edge weights are distinct, the MST is unique.
- **Cycle property:** the unique heaviest edge on any cycle is in **no** MST.
- For every cut, every MST contains **at least one** light edge crossing it. (If not, swapping a lighter crossing edge into the tree would make it lighter.) When there are ties, a particular light edge need not be in every MST.
- The MST **minimises the bottleneck** (maximum edge) too.
- An MST is **not** a shortest-path tree. The shortest path between two vertices need not use MST edges.
- Negative weights are fine for MSTs (unlike [[Dijkstra's Algorithm]]).

## 2-mark questions
> [!question]- State the cut property.
> For any cut respecting A (A ⊆ some MST), a light edge crossing the cut is safe for A.

> [!question]- If all weights are distinct, is the MST unique? Is the converse true?
> Yes, it's unique. The converse is false: a graph with equal weights can still have a unique MST (e.g. when G is itself a tree).

> [!question]- Does adding a constant to all edge weights change the MST? What about squaring them (positive weights)?
> No in both cases. Any order-preserving transformation keeps the same MST because Kruskal only uses the order of the edges. (Shortest paths, by contrast, **do** change when you add a constant.)

> [!question]- Show that a light edge for a cut need not be in every MST.
> A triangle with all weights 1. Every edge is light for some cut, but each MST omits one edge.
