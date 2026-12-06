---
aliases: [SCC, SCCs, STRONGLY-CONNECTED-COMPONENTS, Kosaraju, Component Graph, CLRS 20.5]
tags: [daa, ch20, high-yield]
---
# Strongly Connected Components (CLRS 20.5)
Back to [[00 Home]] · Uses [[Depth-First Search]] and the transpose from [[Graph Representations]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Split the vertices of a directed graph into groups. Two vertices belong to the same group when each one can reach the other by following edges forward. Each group is a strongly connected component, or SCC.
>
> **Idea.** Run DFS twice. The first DFS records finish times. Then reverse every edge and run DFS again, starting each new tree at the unvisited vertex with the latest finish time from the first run. In the reversed graph, every edge that leaves the current SCC leads to an SCC that the second run has already visited. So each search stays trapped inside one SCC, and each tree of the second run is exactly one SCC.
>
> **Picture it.** Think of a city with one-way streets. An SCC is a set of intersections where you can drive from any one of them to any other and back again.

An **SCC** of a directed graph is a maximal set of vertices C such that every pair u, v ∈ C has paths u⇝v and v⇝u.

## How it works, step by step
1. Run DFS on G and write down each vertex's finish time, u.f.
2. Build $G^T$, which is G with every edge reversed.
3. Run DFS on $G^T$. In its main loop, take the vertices in order of decreasing finish time from step 1. A new tree starts only at a vertex that is still WHITE.
4. Each tree from step 3 is one SCC. List its vertices.

## Pseudocode
```
STRONGLY-CONNECTED-COMPONENTS(G)
  1. call DFS(G) to compute finish times u.f
  2. compute G^T (reverse every edge)
  3. call DFS(G^T), but in the main loop consider vertices in DECREASING u.f (from step 1)
  4. output the vertices of each tree in the depth-first forest of step 3 as one SCC
```
**Reading the pseudocode**
- `u.f` is u's finish time from the first DFS, the clock value when DFS was done with u. See [[Depth-First Search]].
- `G^T` is the transpose, written $G^T$ in these notes. It has the same vertices as G, with every edge flipped. Building it from adjacency lists takes $O(V+E)$.
- Line 3 changes only the order of the main loop of DFS. Inside each tree, the search follows the adjacency lists of $G^T$ as usual.
- The depth-first forest is the set of trees that DFS builds, one for each vertex where the main loop starts a new visit.

**$\Theta(V+E)$.** (This is Kosaraju's algorithm.)

## Why it works
> [!tip] The argument in plain words
> $f(C)$ is the latest finish time of any vertex in component C. Here f is a finish time, not a flow. Shrink each SCC to a single dot. The dots and the edges between them form the component graph, and it has no cycles. Lemma 20.14 says that in G, an edge between two components always goes from the one with the larger f(C) to the one with the smaller f(C). Reversing the edges flips that direction. In $G^T$, edges between components go from smaller f(C) to larger f(C). The second DFS starts in the component with the largest f(C). No edge of $G^T$ leads out of that component to an unvisited one, so its tree holds exactly that component. Each later start works the same way, because every component it could leak into is already visited.

- G and $G^T$ have **the same SCCs**.
- The **component graph** $G^{SCC}$ (contract each SCC to a vertex) is a **DAG** (Lemma 20.13).
- **Lemma 20.14:** if there's an edge from SCC C to SCC C' in G, then $f(C) > f(C')$, where $f(C)$ is the latest finish time in C.
- **Corollary 20.15:** in $G^T$, every edge between two components goes from the one with **smaller** f to the one with **larger** f.
- Step 3 starts at the component with the largest f. No $G^T$ edge leaves it to an unvisited component, so its DFS tree is exactly that SCC. The same argument repeats for each later tree. The components come out in topological order of $G^{SCC}$.

## Worked example
G: a→b, b→c, b→e, b→f, c→d, c→g, d→c, d→h, e→a, e→f, f→g, g→f, g→h, h→h

**Step 1** (DFS on G, alphabetical): finish times a16, b15, e14, c12, g11, f10, d7, h6
**Decreasing f:** a, b, e, c, g, f, d, h

**Step 2** $G^T$: b→a, c→b, e→b, f→b, d→c, g→c, c→d, h→d, a→e, f→e, g→f, f→g, h→g, h→h

**Step 3** DFS on $G^T$ in that order:
- start **a**: a→e→b (b→a is GRAY) gives tree {a, e, b}
- next unvisited **c**: c→d (d→c GRAY) gives {c, d}
- next **g**: g→f gives {g, f}
- next **h** gives {h}

**SCCs: {a,b,e}, {c,d}, {f,g}, {h}.** Component DAG: {a,b,e} → {c,d}, {a,b,e} → {f,g}, {c,d} → {f,g}, {c,d} → {h}, {f,g} → {h}.

## The class figure (CLRS Fig 20.9)
The worksheet shows this same graph with times a 13/14, b 11/16, c 1/10, d 8/9, e 12/15, f 3/4, g 2/7, h 5/6. Those come from a DFS that **starts at c**, then b. The decreasing-f order is then b, e, a, c, d, g, h, f, and the SCCs are the same: {a,b,e}, {c,d}, {f,g}, {h}. Full trace: [[WS2 DFS, Topological Sort, SCC - Solutions#3. Strongly connected components (CLRS Fig 20.9)]].
**The SCCs never depend on the DFS order. Only the timestamps do.**

## 2-mark questions
> [!question]- Why is the component graph a DAG?
> If there were a cycle among components, every vertex on it could reach every other, so they would form one SCC, contradicting maximality.

> [!question]- What happens if step 3 uses increasing finish time instead?
> It can fail: the DFS can leak from a sink component into others and merge several SCCs into one tree.

> [!question]- How many SCCs does a DAG have?
> |V|. Every vertex is its own SCC.

> [!question]- Do G and $G^T$ have the same SCCs?
> Yes. u⇝v and v⇝u in G iff v⇝u and u⇝v in $G^T$.
