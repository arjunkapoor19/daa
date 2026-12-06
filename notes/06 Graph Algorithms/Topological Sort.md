---
aliases: [Topological Sorting, TOPOLOGICAL-SORT, Topo Sort, DAG Ordering, CLRS 20.4]
tags: [daa, ch20]
---
# Topological Sort (CLRS 20.4)
Back to [[00 Home]] · Uses [[Depth-First Search]] · Used by [[DAG Shortest Paths]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** You have tasks, and some tasks must happen before others. Each edge (u,v) means u must come before v. Put all the vertices in one line so that every edge points forward. This is possible only when the graph has no cycle. Such a graph is a DAG, a directed acyclic graph.
>
> **Idea.** Run DFS. In a DAG, a vertex finishes only after every vertex it has an edge to has finished. So if you list the vertices from the latest finish time to the earliest, every edge points from left to right.
>
> **Picture it.** Think of getting dressed. Socks must go on before shoes, and undershorts before pants. Any order that respects all such rules is a topological sort.

A **topological sort** of a DAG is a linear ordering of the vertices such that for every edge (u,v), u comes **before** v. It exists **iff the graph is acyclic**.

## How it works, step by step
1. Start with an empty list.
2. Run DFS on the graph.
3. Each time a vertex finishes, put it at the front of the list.
4. When DFS ends, the list is the topological order.

The vertex that finishes last ends up first, so the list is in decreasing order of finish time.

## Pseudocode
```
TOPOLOGICAL-SORT(G)
  call DFS(G) to compute finish times v.f
  as each vertex finishes, insert it onto the FRONT of a linked list
  return the list
```
**Reading the pseudocode**
- `v.f` is v's finish time from DFS, the clock value when DFS is done with v. See [[Depth-First Search]].
- Inserting at the front puts the vertex that finishes last at the start of the list. You never sort the finish times, so the cost is the cost of DFS.
- The procedure does not check for cycles. On a graph with a cycle it still returns a list, but some edge in that list points backward.

So the order is **decreasing finish time**. **$\Theta(V+E)$.**

> [!tip] Theorem 20.12 in plain words
> The claim is that for every edge (u,v), v finishes before u. Look at v's colour when DFS checks the edge from u. If v is GRAY, v is an ancestor of u on the current DFS path, so the edge from u back to v would close a cycle. A DAG has no cycle, so v is never GRAY here. If v is WHITE, DFS visits v now, inside u's visit, so v finishes first. If v is BLACK, v has already finished. In every case v.f < u.f, so v lands to the right of u in the list.

**Theorem 20.12 (correctness):** for any edge (u,v) in a DAG, $v.f < u.f$. When (u,v) is explored, v can't be GRAY (that would be a back edge, so a cycle). If v is WHITE it becomes u's descendant and finishes first. If v is BLACK it has already finished.

## Worked example
DAG: A→B, A→C, B→D, C→D, C→E, D→F, E→F. DFS in alphabetical order:

| v | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| d/f | 1/12 | 2/7 | 8/11 | 3/6 | 9/10 | 4/5 |

Decreasing f: **A, C, E, B, D, F**

(CLRS "getting dressed" example: socks, undershorts, pants, shoes, watch, shirt, belt, tie, jacket (Figure 20.7). The exact order depends on the DFS order.)

## Alternative: Kahn's algorithm (exercise 20.4-5)
Repeatedly output a vertex with in-degree 0 and delete its outgoing edges. $O(V+E)$. If vertices remain and none has in-degree 0, there is a cycle.

## Worksheet problems
- Prof's graph (a) 1→2, 1→4, 4→2, 2→3, 4→5, 4→6, 5→6 gives **1, 4, 5, 6, 2, 3**. The CLRS m…z DAG gives **p, n, o, s, m, r, y, v, x, w, z, u, q, t**. Both are solved in [[WS2 DFS, Topological Sort, SCC - Solutions#2. Topological sort]].
- Exam habit: after writing the order, **check every edge goes left to right**. It takes 20 seconds and catches slips.
- Unless told otherwise, use alphabetical/numeric order for the main loop and the adjacency lists (CLRS exercise convention). If the question gives a different order, follow it.

## 2-mark questions
> [!question]- Is the topological order unique?
> Not in general. It is unique iff the DAG has a Hamiltonian path (consecutive vertices in the order are joined by edges).

> [!question]- What does TOPOLOGICAL-SORT output on a graph with a cycle?
> A list, but it's not a valid topological order. Detect the cycle by finding a back edge during DFS.

> [!question]- Why sort by decreasing finish time and not increasing discovery time?
> For every edge (u,v), $v.f<u.f$, which DFS guarantees. Discovery order doesn't guarantee that: with edges A→B and C→A, visiting A first gives discovery order A, B, C, which breaks C→A.
