---
aliases: [DFS, Depth First Search, Parenthesis Theorem, White-path Theorem, Edge Classification, Back Edge, CLRS 20.3]
tags: [daa, ch20, high-yield]
---
# Depth-First Search (CLRS 20.3)
Back to [[00 Home]] · Used by [[Topological Sort]] and [[Strongly Connected Components]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Visit every vertex of a graph, and record when you enter and when you leave each one. [[Topological Sort]], cycle detection, and [[Strongly Connected Components]] all build on that record.
>
> **Idea.** From the current vertex, follow an edge to a vertex you haven't seen and keep going deeper. When a vertex has no unseen neighbours left, back up one step and try the next edge there. When the search from one start vertex is done, start again from any vertex still unseen. Each start grows one tree, so the result is a forest.
>
> **Picture it.** You explore a maze. You follow one corridor until a dead end, then walk back to the last junction that has a corridor you haven't tried.

## How it works, step by step
1. Colour every vertex WHITE, which means not yet seen. Set the clock `time` to 0.
2. Go through the vertices in order. For each one that is still WHITE, start a visit from it.
3. To visit u, add 1 to the clock and write the clock value on u as its discovery time, u.d. Colour u GRAY.
4. Go through u's neighbours in order. When a neighbour v is still WHITE, record u as v's parent and visit v. That visit runs to the end before you look at u's next neighbour.
5. When you have checked all of u's neighbours, add 1 to the clock and write the clock value on u as its finish time, u.f. Colour u BLACK.

> [!tip] Timestamps and colours in plain words
> DFS keeps one clock, `time`, that goes up by 1 at every discovery and at every finish. u.d and u.f are readings of that clock. They are not distances, even though BFS and Dijkstra use u.d for a distance.
> - **u.d**, the discovery time, is when DFS first reaches u.
> - **u.f**, the finish time, is when DFS has finished every visit that started from u and leaves u for good.
>
> The colours show where a vertex is in that life. WHITE means DFS hasn't reached it yet. GRAY means DFS has reached it but is still exploring below it, so it lies on the current path from the start vertex. BLACK means DFS is done with it. Each vertex gets one discovery tick and one finish tick, so every timestamp is between 1 and 2|V|.

## Pseudocode
Go as deep as possible, then backtrack. Produces a **depth-first forest** and two timestamps per vertex: $u.d$ (discovered, turns GRAY) and $u.f$ (finished, turns BLACK). Times run from 1 to 2|V|, and $u.d < u.f$.

```
DFS(G)
  for each u in G.V:  u.color = WHITE; u.π = NIL
  time = 0
  for each u in G.V
      if u.color == WHITE:  DFS-VISIT(G, u)

DFS-VISIT(G, u)
  time = time + 1;  u.d = time;  u.color = GRAY
  for each v in G.Adj[u]
      if v.color == WHITE
          v.π = u
          DFS-VISIT(G, v)
  time = time + 1;  u.f = time;  u.color = BLACK
```
**Reading the pseudocode**
- `DFS(G)` colours every vertex WHITE, clears every parent, and sets the clock to 0. Its second loop starts a new tree at each vertex that is still WHITE.
- `u.π` is the vertex that discovered u. It stays NIL for the root of each tree.
- `time` is one global clock. Every call of `DFS-VISIT` shares it.
- `DFS-VISIT(G, u)` explores everything it can reach from u through WHITE vertices. Its first line stamps u.d, and its last line stamps u.f.
- `for each v in G.Adj[u]` looks at every edge leaving u. Only a WHITE neighbour causes a recursive call. DFS skips GRAY and BLACK neighbours, but their colour tells you the edge type.

**$\Theta(V+E)$.**

## Theorems
> [!tip] The theorems in plain words
> v is a **descendant** of u when v is below u in the same depth-first tree, so following parent links up from v reaches u. Think of u's interval as the stretch of clock time from u.d to u.f.
>
> **Parenthesis theorem.** Write "(u" when DFS discovers u and "u)" when it finishes u. The result is always properly nested, like brackets in arithmetic. Two intervals never partly overlap. Either one interval sits inside the other, and then the inner vertex is a descendant of the outer one. Or the two intervals are completely separate, and neither vertex is a descendant of the other.
>
> **White-path theorem.** At the moment DFS discovers u, look at the vertices that are still WHITE. v ends up as a descendant of u exactly when you can walk from u to v using only those WHITE vertices.

> [!important] Parenthesis theorem (20.7)
> For any u, v exactly one of these holds:
> - $[u.d, u.f]$ and $[v.d, v.f]$ are disjoint (neither is a descendant of the other), or
> - $[u.d,u.f]$ lies entirely inside $[v.d,v.f]$ (u is a descendant of v), or vice versa.
>
> **Corollary:** v is a proper descendant of u ⟺ $u.d < v.d < v.f < u.f$.

> [!important] White-path theorem (20.9)
> v is a descendant of u ⟺ at time $u.d$ there is a path from u to v consisting **entirely of WHITE vertices**.

## Edge classification (when exploring (u,v), look at v's colour)
> [!tip] Telling the four edge types apart
> When DFS checks edge (u,v) from u, the colour of v decides the type.
> - **Tree edge.** v is WHITE. DFS has not reached v before, so it goes down this edge and v becomes u's child.
> - **Back edge.** v is GRAY. v is still being explored, so v is u itself or an ancestor of u on the current path. The edge points back up the tree. In a directed graph, a back edge means a cycle.
> - **Forward edge.** v is BLACK and u.d < v.d. v was discovered after u and has already finished, so v is a descendant of u. The edge is a shortcut down the tree that DFS did not use.
> - **Cross edge.** v is BLACK and u.d > v.d. v finished before u was discovered, so neither vertex is an ancestor of the other. The edge crosses to another branch or another tree.

| Edge type | Meaning | v's colour | Timestamps |
|---|---|---|---|
| **Tree** | v discovered via this edge | WHITE | $u.d<v.d<v.f<u.f$ |
| **Back** | to an ancestor (includes self-loops) | GRAY | $v.d\le u.d<u.f\le v.f$ |
| **Forward** | non-tree edge to a descendant | BLACK, $u.d<v.d$ | $u.d<v.d<v.f<u.f$ |
| **Cross** | everything else (other subtree or tree) | BLACK, $u.d>v.d$ | $v.d<v.f<u.d<u.f$ |

- **Theorem 20.10:** in an **undirected** graph every edge is a **tree** or **back** edge (no forward or cross edges).
- **Lemma 20.11:** a directed graph is **acyclic ⟺ DFS yields no back edges**.

## Worked example (CLRS SCC graph), vertices in alphabetical order
Edges: a→b, b→c, b→e, b→f, c→d, c→g, d→c, d→h, e→a, e→f, f→g, g→f, g→h, h→h

| v | a | b | c | d | e | f | g | h |
|---|---|---|---|---|---|---|---|---|
| d/f | 1/16 | 2/15 | 3/12 | 4/7 | 13/14 | 9/10 | 8/11 | 5/6 |

Parenthesis structure: (a (b (c (d (h h) d) (g (f f) g) c) (e e) b) a)

Edges: **Tree:** a→b, b→c, c→d, d→h, c→g, g→f, b→e. **Back:** d→c, h→h, f→g, e→a. **Forward:** b→f. **Cross:** g→h, e→f.

## How to present a DFS answer (prof's worksheet format)
The worksheet gives the CLRS pseudocode and a graph with the first vertex marked "1/". Full marks need:
1. An **event table**: time, event (discover or finish), and the edge type at the moment each non-tree edge is examined.
2. The final **d/f table**.
3. **Edge classification** (tree, back, forward, cross), using colours: WHITE → tree, GRAY → back, BLACK with u.d < v.d → forward, BLACK with u.d > v.d → cross.
4. The **parenthesis structure** and the depth-first forest.

Remember that a **self-loop is always a back edge**.
Worked example (the CLRS u, v, w, x, y, z graph from the worksheet): [[WS2 DFS, Topological Sort, SCC - Solutions#1. DFS (CLRS Fig 20.4 graph)]]. More practice: [[Set - DFS, Topo, SCC (worksheet style)]].

## 2-mark questions
> [!question]- How do you detect a cycle in a directed graph?
> Run DFS. There is a cycle iff some edge is a back edge (it leads to a GRAY vertex). $O(V+E)$.

> [!question]- Why are there no forward or cross edges in an undirected DFS?
> When (u,v) is first explored from u, if v is WHITE it becomes a tree edge. If v were already BLACK, v would have explored (v,u) earlier while u was WHITE or GRAY, so the edge would already be classified as tree or back.

> [!question]- If u.d = 4, u.f = 9, v.d = 5, v.f = 6, what is the relationship?
> $[5,6]\subset[4,9]$, so v is a descendant of u.

> [!question]- Give a counterexample to: "if there's a path u⇝v and u.d < v.d, then v is a descendant of u".
> Edges w→u, w→v, u→w with DFS starting at w and visiting u first: then w.d < u.d < v.d, and u⇝v via w, but v is not a descendant of u (v is discovered from w after u finishes).
