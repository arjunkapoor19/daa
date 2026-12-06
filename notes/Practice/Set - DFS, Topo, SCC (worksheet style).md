---
aliases: [DFS Practice Set 2, Graph Traversal Practice]
tags: [daa, practice, ch20]
---
# Practice Set: DFS, Topological Sort, SCC (same pattern as Worksheet 2)
Back to [[00 Home]] · Solved original: [[WS2 DFS, Topological Sort, SCC - Solutions]]
Notes: [[Depth-First Search]] · [[Topological Sort]] · [[Strongly Connected Components]] · [[Breadth-First Search]]

Use alphabetical/numeric order for the main loop and the adjacency lists. All answers were checked in code.

## Part A: Subjective problems

### Q1. DFS
Directed graph: a→b, a→c, b→d, c→b, c→e, d→a, d→f, e→f, e→g, g→e.
(a) Give d/f for every vertex. (b) Classify every edge. (c) Write the parenthesis structure. (d) Is the graph acyclic? Justify using (b).

> [!success]- Solution
> **(a)**
> | v | a | b | c | d | e | f | g |
> |---|---|---|---|---|---|---|---|
> | d/f | 1/14 | 2/7 | 8/13 | 3/6 | 9/12 | 4/5 | 10/11 |
>
> **(b)** Tree: (a,b), (b,d), (d,f), (a,c), (c,e), (e,g). **Back:** (d,a), (g,e). **Cross:** (c,b) (b finished at 7, before c was discovered at 8), (e,f). Forward: none.
> **(c)** (a (b (d (f f) d) b) (c (e (g g) e) c) a)
> **(d)** **No.** The back edge (d,a) closes the cycle a→b→d→a, and (g,e) closes e→g→e. A directed graph is acyclic iff DFS finds no back edge.

### Q2. Topological sort
(a) DAG: 1→2, 1→3, 2→4, 3→4, 3→5, 4→6, 5→6, 7→5, 7→6. Run TOPOLOGICAL-SORT and show the d/f times.
(b) Course prerequisites: Calc→LinAlg, Calc→Prob, Prog→DS, DS→Algo, Discrete→Algo, LinAlg→ML, Prob→ML, Algo→ML. Give a valid semester order using TOPOLOGICAL-SORT (vertices in alphabetical order).
(c) How many different topological orders does the DAG 1→2, 1→3, 2→4, 3→4 have?

> [!success]- Solution
> **(a)**
> | v | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
> |---|---|---|---|---|---|---|---|
> | d/f | 1/12 | 2/7 | 8/11 | 3/6 | 9/10 | 4/5 | 13/14 |
>
> **Order: 7, 1, 3, 5, 2, 4, 6.** Vertex 7 starts a second DFS tree but finishes last, so it goes first.
> **(b)** Alphabetical order: Algo, Calc, DS, Discrete, LinAlg, ML, Prob, Prog.
> d/f: Algo 1/4, ML 2/3, Calc 5/10, LinAlg 6/7, Prob 8/9, DS 11/12, Discrete 13/14, Prog 15/16.
> **Order: Prog, Discrete, DS, Calc, Prob, LinAlg, Algo, ML.**
> **(c)** 2: 1, 2, 3, 4 and 1, 3, 2, 4.

### Q3. Strongly connected components
Edges: A→B, B→C, B→D, C→A, D→E, E→D, E→F, F→I, G→F, G→H, H→I, I→G.
(a) Run STRONGLY-CONNECTED-COMPONENTS: give the step-1 finish times, $G^T$, the step-3 order and the trees. (b) Draw the component DAG. (c) What is the minimum number of edges to add so the whole graph becomes strongly connected?

> [!success]- Solution
> **(a)** Step 1, DFS(G) from A:
> | v | A | B | C | D | E | F | G | H | I |
> |---|---|---|---|---|---|---|---|---|---|
> | d/f | 1/18 | 2/17 | 3/4 | 5/16 | 6/15 | 7/14 | 9/12 | 10/11 | 8/13 |
>
> Structure: (A (B (C C) (D (E (F (I (G (H H) G) I) F) E) D) B) A)
> $G^T$: B→A, C→B, D→B, A→C, E→D, D→E, F→E, I→F, F→G, H→G, I→H, G→I
> Decreasing f: **A, B, D, E, F, I, G, H, C**
> Step 3 on $G^T$: from A: A→C→B, giving **{A, B, C}**. From D: D→E, giving **{D, E}**. From F: F→G→I→H, giving **{F, G, H, I}**.
> **(b)** {A,B,C} → {D,E} → {F,G,H,I}, a chain.
> **(c)** 1 edge. Add an edge from the sink component to the source component, e.g. I→A. (In general the answer is max(#sources, #sinks) of the component DAG, when it has more than one component.)

### Q4. Short theory (2 marks each)
(a) State the white-path theorem. (b) u.d = 4, u.f = 9, v.d = 6, v.f = 11. Is this possible? (c) Why does TOPOLOGICAL-SORT run in Θ(V + E)? (d) Give a graph where a vertex u has an edge to v, u.d < v.d, but (u,v) is not a tree edge.

> [!success]- Solution
> **(a)** v is a descendant of u in the DFS forest iff, at time u.d, there is a path from u to v made up entirely of white vertices.
> **(b)** **Impossible.** The intervals [4,9] and [6,11] overlap without one containing the other, which violates the parenthesis theorem.
> **(c)** DFS takes Θ(V + E), and inserting each vertex at the front of a linked list is O(1), V times.
> **(d)** u→w, w→v, u→v with w first in u's list: the DFS goes u→w→v, so v is a descendant when (u,v) is examined. (u,v) is a **forward** edge.

---

## Part B: Multiple-choice questions

**D1.** DFS on a graph stored as an adjacency matrix takes
(a) Θ(V + E) (b) Θ(V²) (c) Θ(E lg V) (d) Θ(VE)
> [!success]- Answer
> **(b)**

**D2.** In a DFS of an **undirected** graph, the possible edge types are
(a) tree only (b) tree and back (c) tree, back, forward (d) all four
> [!success]- Answer
> **(b)**

**D3.** While exploring edge (u, v), v is GRAY. The edge is a
(a) tree edge (b) back edge (c) forward edge (d) cross edge
> [!success]- Answer
> **(b)**

**D4.** u.d = 2, u.f = 5, v.d = 6, v.f = 9, and there is an edge (v, u). It is a
(a) tree edge (b) back edge (c) forward edge (d) cross edge
> [!success]- Answer
> **(d)**: u finished before v was discovered, so the two are unrelated.

**D5.** u.d = 3, u.f = 8, v.d = 5, v.f = 6. Then
(a) u is a descendant of v (b) v is a descendant of u (c) neither (d) this is impossible
> [!success]- Answer
> **(b)**: [5,6] ⊂ [3,8].

**D6.** A directed graph is acyclic iff a DFS yields no
(a) tree edges (b) back edges (c) forward edges (d) cross edges
> [!success]- Answer
> **(b)**

**D7.** TOPOLOGICAL-SORT orders the vertices by
(a) increasing d (b) decreasing d (c) increasing f (d) decreasing f
> [!success]- Answer
> **(d)**

**D8.** The number of SCCs of a DAG with n vertices is
(a) 1 (b) n (c) n − 1 (d) depends on the edges
> [!success]- Answer
> **(b)**

**D9.** In the SCC algorithm, the second DFS is run on
(a) G in increasing f (b) $G^T$ in increasing f (c) $G^T$ in decreasing f (d) G in decreasing f
> [!success]- Answer
> **(c)**

**D10.** The component graph $G^{SCC}$ is always
(a) a tree (b) strongly connected (c) a DAG (d) bipartite
> [!success]- Answer
> **(c)**

**D11.** Computing $G^T$ from adjacency lists takes
(a) O(V) (b) O(E) (c) O(V + E) (d) O(V²)
> [!success]- Answer
> **(c)**

**D12.** A DFS of a directed graph from vertex r produces a single tree containing every vertex. Then
(a) G is strongly connected (b) every vertex is reachable from r (c) G is acyclic (d) G has no cross edges
> [!success]- Answer
> **(b)**: G need not be strongly connected. For example, r→x alone gives one tree.

**D13.** The largest timestamp in a DFS of a graph with |V| vertices is
(a) |V| (b) 2|V| (c) |V| + |E| (d) 2|E|
> [!success]- Answer
> **(b)**

**D14.** Which pair of intervals can NOT both occur in one DFS?
(a) [1,10], [2,5] (b) [1,4], [5,8] (c) [1,6], [3,8] (d) [2,3], [4,7]
> [!success]- Answer
> **(c)**: they partially overlap.

**D15.** A self-loop (v, v) is always classified as a
(a) tree edge (b) back edge (c) forward edge (d) cross edge
> [!success]- Answer
> **(b)**: v is GRAY when its own edge is explored.
