---
aliases: [Kruskal, MST-KRUSKAL, Kruskal MST, CLRS 21.2 Kruskal]
tags: [daa, ch21, high-yield]
---
# Kruskal's Algorithm (CLRS 21.2)
Back to [[00 Home]] · Theory: [[Minimum Spanning Tree]] · Alternative: [[Prim's Algorithm]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Find a minimum spanning tree, or MST, of a connected weighted graph whose edges have no direction. An MST is a set of edges with no cycle that links every vertex at the lowest total weight. See [[Minimum Spanning Tree]].
>
> **Idea.** Look at the edges from cheapest to most expensive. Take an edge if its two ends are not yet connected by the edges you already took. Skip it if they are, because it would close a cycle. Each edge you take is safe. When you take an edge (u,v), every cheaper edge has already been taken or skipped, so no cheaper edge leaves the tree that holds u. No edge out of that tree costs less than (u,v), so the cut property says (u,v) is safe.

## How it works, step by step
1. Make each vertex a tree on its own. You start with $|V|$ one-vertex trees and no edges, where $|V|$ is the number of vertices.
2. Sort all the edges by weight, cheapest first.
3. Take the next edge (u,v) in that order.
4. If u and v are in different trees, add the edge. Their two trees merge into one.
5. If u and v are already in the same tree, skip the edge. It would make a cycle.
6. Repeat steps 3 to 5 for every edge. The edges you added form an MST.

Once you have added $|V|-1$ edges, all the vertices are in one tree, so every later edge would make a cycle. When you work by hand, you can stop there.

## Pseudocode
Grow a **forest**. Scan the edges in increasing weight order and add an edge if it connects **two different trees** (it doesn't make a cycle). Uses a **disjoint-set (union-find)** structure.

```
MST-KRUSKAL(G, w)
  A = ∅
  for each vertex v in G.V:  MAKE-SET(v)
  sort G.E into nondecreasing order by weight w
  for each edge (u,v) in sorted order
      if FIND-SET(u) ≠ FIND-SET(v)
          A = A ∪ {(u,v)}
          UNION(u, v)
  return A
```

**Reading the pseudocode**
- `A` is the set of edges chosen so far. `∅` is the empty set, so A starts with no edges.
- `MAKE-SET(v)` puts v in a group of its own. Each group is the set of vertices in one tree of the forest.
- "Nondecreasing order" means cheapest first. Edges with equal weights can come in any order.
- `FIND-SET(u)` returns a name for the group that holds u. Two vertices are in the same tree exactly when FIND-SET gives the same name for both.
- `FIND-SET(u) ≠ FIND-SET(v)` asks whether u and v are in different trees. If they are, the edge (u,v) cannot make a cycle.
- `UNION(u, v)` merges the groups of u and v, because the new edge joins their two trees into one.

## Running time
> [!tip] The running time in plain words
> Two costs add up. Sorting the edges costs $O(E\lg E)$. The FIND-SET and UNION calls cost $O((V+E)\alpha(V))$. The function $\alpha(V)$ grows so slowly that it is at most 4 for any graph you could store, so this part is close to linear. Sorting is the larger cost. A graph has fewer than $|V|^2$ edges, so $\lg E$ is less than $2\lg V$. That turns $O(E\lg E)$ into $O(E\lg V)$.

Sorting takes $O(E\lg E)$. The $O(E)$ FIND/UNION operations with union by rank + path compression take $O((V+E)\alpha(V))$. Since $|E|<|V|^2$, $\lg E = O(\lg V)$.
**Total $O(E\lg V)$.** If the edges are already sorted, or the weights are small integers you can counting-sort, it's almost linear: $O(E\,\alpha(V))$.

## Worked example (CLRS graph)
Edges: a–b 4, a–h 8, b–c 8, b–h 11, c–d 7, c–f 4, c–i 2, d–e 9, d–f 14, e–f 10, f–g 2, g–h 1, g–i 6, h–i 7

| Edge | w | Action |
|---|---|---|
| g–h | 1 | ✅ add |
| c–i | 2 | ✅ add |
| f–g | 2 | ✅ add |
| a–b | 4 | ✅ add |
| c–f | 4 | ✅ add (joins {c,i} with {f,g,h}) |
| g–i | 6 | ❌ cycle (g, i already connected) |
| c–d | 7 | ✅ add |
| h–i | 7 | ❌ cycle |
| a–h | 8 | ✅ add (joins {a,b} with the big tree) |
| b–c | 8 | ❌ cycle |
| d–e | 9 | ✅ add. That's 8 edges = V−1, so stop. |

**MST weight = 1+2+2+4+4+7+8+9 = 37.** (Choosing b–c instead of a–h at the tie gives a different MST with the same weight.)

## 2-mark questions
> [!question]- What data structure does Kruskal use and why?
> Disjoint-set forest (union-find): FIND-SET to test whether u and v are in the same tree (would the edge make a cycle?), UNION to merge trees. Nearly O(1) amortised per operation.

> [!question]- Kruskal's complexity?
> $O(E\lg V)$, dominated by sorting the edges.

> [!question]- Kruskal or Prim for a sparse graph? Dense?
> Sparse: either is $O(E\lg V)$. Kruskal is simple. Dense ($E \approx V^2$): Prim with an array ($O(V^2)$) or a Fibonacci heap ($O(E+V\lg V)$) is better than Kruskal's $O(V^2\lg V)$.
