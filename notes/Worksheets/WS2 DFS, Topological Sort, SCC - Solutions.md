---
aliases: [DFS Worksheet, Worksheet 2, Practice Questions DFS Topo SCC]
tags: [daa, worksheet, ch20]
---
# Worksheet 2 Solutions: DFS, Topological Sort, SCC
Back to [[00 Home]] · More like this: [[Set - DFS, Topo, SCC (worksheet style)]]
Notes: [[Depth-First Search]] · [[Topological Sort]] · [[Strongly Connected Components]]

Convention (as in CLRS): the main loop takes vertices in **alphabetical/numeric order**, and so do the adjacency lists, unless the figure forces otherwise. Timestamps are written **d/f**.

---

## 1. DFS (CLRS Fig 20.4 graph)
Edges: u→v, u→x, v→y, w→y, w→z, x→v, y→x, z→z (self-loop). The sheet starts at u (1/).

### Event-by-event trace (write it like this in the exam)
| time | event | stack (gray) |
|---|---|---|
| 1 | discover u | u |
| 2 | discover v (u→v, tree) | u v |
| 3 | discover y (v→y, tree) | u v y |
| 4 | discover x (y→x, tree) | u v y x |
| – | x→v: v is GRAY, **back** edge | |
| 5 | finish x | u v y |
| 6 | finish y | u v |
| 7 | finish v | u |
| – | u→x: x is BLACK and u.d < x.d, **forward** edge | |
| 8 | finish u | ∅ |
| 9 | discover w (new tree) | w |
| – | w→y: y is BLACK and w.d > y.d, **cross** edge | |
| 10 | discover z (w→z, tree) | w z |
| – | z→z: z is GRAY, **back** edge (self-loops are always back edges) | |
| 11 | finish z | w |
| 12 | finish w | ∅ |

| v | u | v | w | x | y | z |
|---|---|---|---|---|---|---|
| d/f | 1/8 | 2/7 | 9/12 | 4/5 | 3/6 | 10/11 |

**Edge classes:** Tree: (u,v), (v,y), (y,x), (w,z). Back: (x,v), (z,z). Forward: (u,x). Cross: (w,y).
**Parenthesis structure:** (u (v (y (x x) y) v) u) (w (z z) w)
**Depth-first forest:** two trees, u→v→y→x and w→z.
The graph has a cycle (there are back edges), so it **cannot** be topologically sorted.

---

## 2. Topological sort

### (a) Graph: 1→2, 1→4, 4→2, 2→3, 4→5, 4→6, 5→6
DFS from 1 (numeric order):

| v | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| d/f | 1/12 | 2/5 | 3/4 | 6/11 | 7/10 | 8/9 |

Finishing order (each vertex is inserted at the front of the list when it finishes): 3, 2, 6, 5, 4, 1
**Topological order (decreasing f): 1, 4, 5, 6, 2, 3**

Check: 1→2 ✓, 1→4 ✓, 4→2 ✓ (4 comes before 2), 2→3 ✓, 4→5 ✓, 4→6 ✓, 5→6 ✓. Edge classes: (4,2) is a cross edge and (4,6) is a forward edge. There are no back edges, which confirms the graph is a DAG.
(Other valid orders exist, e.g. 1, 4, 2, 3, 5, 6. The question wants the one TOPOLOGICAL-SORT produces.)

### (b) CLRS Fig 20.8 DAG (m … z)
Edges: m→q, m→r, m→x, n→o, n→q, n→u, o→r, o→s, o→v, p→o, p→s, p→z, q→t, r→u, r→y, s→r, u→t, v→w, v→x, w→z, y→v

DFS with everything alphabetical:

| v | m | n | o | p | q | r | s | t | u | v | w | x | y | z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| d | 1 | 21 | 22 | 27 | 2 | 6 | 23 | 3 | 7 | 10 | 11 | 15 | 9 | 12 |
| f | 20 | 26 | 25 | 28 | 5 | 19 | 24 | 4 | 8 | 17 | 14 | 16 | 18 | 13 |

Parenthesis structure: (m (q (t t) q) (r (u u) (y (v (w (z z) w) (x x) v) y) r) m) (n (o (s s) o) n) (p p)

**Topological order: p, n, o, s, m, r, y, v, x, w, z, u, q, t**

(Non-tree edges: u→t, o→r, s→r, o→v, n→q, n→u, p→o, p→s and p→z are cross edges; m→x is a forward edge. There are no back edges.)

---

## 3. Strongly connected components (CLRS Fig 20.9)
Edges: a→b, b→c, b→e, b→f, c→d, c→g, d→c, d→h, e→a, e→f, f→g, g→f, g→h, h→h

**Step 1, DFS(G).** The sheet's timestamps come from starting at **c** (adjacency of c is g then d; of g, f then h) and then starting a new tree at **b**:

| v | a | b | c | d | e | f | g | h |
|---|---|---|---|---|---|---|---|---|
| d/f | 13/14 | 11/16 | 1/10 | 8/9 | 12/15 | 3/4 | 2/7 | 5/6 |

Structure: (c (g (f f) (h h) g) (d d) c) (b (e (a a) e) b)

**Step 2, $G^T$** (reverse every edge): b→a, c→b, e→b, f→b, d→c, g→c, c→d, h→d, a→e, f→e, g→f, f→g, h→g, h→h

**Step 3, DFS($G^T$) in decreasing f:** b (16), e (15), a (14), c (10), d (9), g (7), h (6), f (4)

| Start | Explore in $G^T$ | Tree = SCC |
|---|---|---|
| b | b→a→e (e→b is gray) | **{b, a, e}** |
| c | c→d (c→b is black, d→c is gray) | **{c, d}** |
| g | g→f (g→c is black, f→b and f→e are black) | **{g, f}** |
| h | h (h→d and h→g are black) | **{h}** |

**SCCs: {a, b, e}, {c, d}, {f, g}, {h}.**
**Component DAG:** {a,b,e} → {c,d}, {a,b,e} → {f,g}, {c,d} → {f,g}, {c,d} → {h}, {f,g} → {h}.
The trees of step 3 come out in topological order of the component DAG.

> [!note] Different start, same answer
> Starting step 1 at a (alphabetical) gives different times (a 1/16, b 2/15, c 3/12, d 10/11, e 13/14, f 5/6, g 4/9, h 7/8), but the **same SCCs**. The SCCs never depend on the DFS order. Only the timestamps do.
