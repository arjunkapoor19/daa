---
aliases: [MST Practice Set]
tags: [daa, practice, ch21]
---
# Practice Set: Minimum Spanning Trees (worksheet pattern)
Back to [[00 Home]]
Notes: [[Minimum Spanning Tree]] · [[Kruskal's Algorithm]] · [[Prim's Algorithm]]

There's no worksheet for this chapter yet. These follow the same pattern as the others: traces, a "for what values / is it unique" twist, and MCQs. All answers were checked in code.

**Graph G** (undirected): A–B 4, A–C 3, B–C 5, B–D 2, C–D 7, C–E 8, D–E 6, D–F 9, E–F 4, E–G 5, F–G 3, F–H 6, G–H 7

## Part A: Subjective problems

### M1. Kruskal
(a) Run Kruskal on G. List the edges in sorted order and say whether each is accepted or rejected (and why). (b) Give the MST and its weight. (c) G has several pairs of equal weights. Is the MST still unique? Justify.

> [!success]- Solution
> **(a)**
> | Edge | w | Action |
> |---|---|---|
> | B–D | 2 | ✅ |
> | A–C | 3 | ✅ |
> | F–G | 3 | ✅ |
> | A–B | 4 | ✅ (joins {A,C} and {B,D}) |
> | E–F | 4 | ✅ |
> | B–C | 5 | ❌ B and C are already connected (B–A–C) |
> | E–G | 5 | ❌ cycle E–F–G |
> | D–E | 6 | ✅ (joins {A,B,C,D} and {E,F,G}) |
> | F–H | 6 | ✅ that's 7 edges = V − 1, so stop |
> | (C–D 7, G–H 7, C–E 8, D–F 9) | | ❌ would all form cycles |
>
> **(b)** MST = {BD, AC, FG, AB, EF, DE, FH}, weight 2 + 3 + 3 + 4 + 4 + 6 + 6 = **28**.
> **(c) Yes, it's unique.** Every rejected edge is the **strictly** heaviest edge on the cycle it would close: B–C (5) on A–B–C, which has 4 and 3. E–G (5) on E–F–G, which has 4 and 3. G–H (7) on G–F–H, which has 3 and 6. C–D (7), C–E (8) and D–F (9) likewise. By the cycle property none of them is in any MST, so only the chosen 7 edges remain. Distinct weights are sufficient for uniqueness, but not necessary.

### M2. Prim
Run Prim on G from root A. After each EXTRACT-MIN, show the extracted vertex, its key and π, and the keys that change.

> [!success]- Solution
> Row $key^{(k)}$ holds every key after the k-th EXTRACT-MIN and the key updates it causes. The Extracted column names that vertex. Its key and π are in its own column of row k, and bold marks the keys that changed. The layout follows [[Bellman-Ford#The matrix method: d(k) and π(k)]].
>
> **W** (row = from, column = to)
>
> | | A | B | C | D | E | F | G | H |
> |---|---|---|---|---|---|---|---|---|
> | **A** | 0 | 4 | 3 | ∞ | ∞ | ∞ | ∞ | ∞ |
> | **B** | 4 | 0 | 5 | 2 | ∞ | ∞ | ∞ | ∞ |
> | **C** | 3 | 5 | 0 | 7 | 8 | ∞ | ∞ | ∞ |
> | **D** | ∞ | 2 | 7 | 0 | 6 | 9 | ∞ | ∞ |
> | **E** | ∞ | ∞ | 8 | 6 | 0 | 4 | 5 | ∞ |
> | **F** | ∞ | ∞ | ∞ | 9 | 4 | 0 | 3 | 6 |
> | **G** | ∞ | ∞ | ∞ | ∞ | 5 | 3 | 0 | 7 |
> | **H** | ∞ | ∞ | ∞ | ∞ | ∞ | 6 | 7 | 0 |
>
> **The key rows** (bold marks a value that changed)
>
> | | Extracted | A | B | C | D | E | F | G | H |
> |---|---|---|---|---|---|---|---|---|---|
> | $key^{(0)}$ |  | 0 | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ |
> | $key^{(1)}$ | A | 0 | **4** | **3** | ∞ | ∞ | ∞ | ∞ | ∞ |
> | $key^{(2)}$ | C | 0 | 4 | 3 | **7** | **8** | ∞ | ∞ | ∞ |
> | $key^{(3)}$ | B | 0 | 4 | 3 | **2** | 8 | ∞ | ∞ | ∞ |
> | $key^{(4)}$ | D | 0 | 4 | 3 | 2 | **6** | **9** | ∞ | ∞ |
> | $key^{(5)}$ | E | 0 | 4 | 3 | 2 | 6 | **4** | **5** | ∞ |
> | $key^{(6)}$ | F | 0 | 4 | 3 | 2 | 6 | 4 | **3** | **6** |
> | $key^{(7)}$ | G | 0 | 4 | 3 | 2 | 6 | 4 | 3 | 6 |
> | $key^{(8)}$ | H | 0 | 4 | 3 | 2 | 6 | 4 | 3 | 6 |
>
> **The π rows**
>
> | | Extracted | A | B | C | D | E | F | G | H |
> |---|---|---|---|---|---|---|---|---|---|
> | $\pi^{(0)}$ |  | NIL | NIL | NIL | NIL | NIL | NIL | NIL | NIL |
> | $\pi^{(1)}$ |  | NIL | A | A | NIL | NIL | NIL | NIL | NIL |
> | $\pi^{(2)}$ |  | NIL | A | A | C | C | NIL | NIL | NIL |
> | $\pi^{(3)}$ |  | NIL | A | A | B | C | NIL | NIL | NIL |
> | $\pi^{(4)}$ |  | NIL | A | A | B | D | D | NIL | NIL |
> | $\pi^{(5)}$ |  | NIL | A | A | B | D | E | E | NIL |
> | $\pi^{(6)}$ |  | NIL | A | A | B | D | E | F | F |
> | $\pi^{(7)}$ |  | NIL | A | A | B | D | E | F | F |
> | $\pi^{(8)}$ |  | NIL | A | A | B | D | E | F | F |
>
> > [!example]- Working for step 1 (extract A, key(A) = 0)
> > | Neighbour | Check |
> > |---|---|
> > | B | 4 < ∞, so key(B) = 4, π(B) = A |
> > | C | 3 < ∞, so key(C) = 3, π(C) = A |
>
> > [!example]- Working for step 2 (extract C, key(C) = 3)
> > | Neighbour | Check |
> > |---|---|
> > | A | already in the tree, skip |
> > | B | 5, not < 4 |
> > | D | 7 < ∞, so key(D) = 7, π(D) = C |
> > | E | 8 < ∞, so key(E) = 8, π(E) = C |
>
> > [!example]- Working for step 3 (extract B, key(B) = 4)
> > | Neighbour | Check |
> > |---|---|
> > | A | already in the tree, skip |
> > | C | already in the tree, skip |
> > | D | 2 < 7, so key(D) = 2, π(D) = B |
>
> > [!example]- Working for step 4 (extract D, key(D) = 2)
> > | Neighbour | Check |
> > |---|---|
> > | B | already in the tree, skip |
> > | C | already in the tree, skip |
> > | E | 6 < 8, so key(E) = 6, π(E) = D |
> > | F | 9 < ∞, so key(F) = 9, π(F) = D |
>
> > [!example]- Working for step 5 (extract E, key(E) = 6)
> > | Neighbour | Check |
> > |---|---|
> > | C | already in the tree, skip |
> > | D | already in the tree, skip |
> > | F | 4 < 9, so key(F) = 4, π(F) = E |
> > | G | 5 < ∞, so key(G) = 5, π(G) = E |
>
> > [!example]- Working for step 6 (extract F, key(F) = 4)
> > | Neighbour | Check |
> > |---|---|
> > | D | already in the tree, skip |
> > | E | already in the tree, skip |
> > | G | 3 < 5, so key(G) = 3, π(G) = F |
> > | H | 6 < ∞, so key(H) = 6, π(H) = F |
>
> > [!example]- Working for step 7 (extract G, key(G) = 3)
> > | Neighbour | Check |
> > |---|---|
> > | E | already in the tree, skip |
> > | F | already in the tree, skip |
> > | H | 7, not < 6 |
>
> > [!example]- Working for step 8 (extract H, key(H) = 6)
> > | Neighbour | Check |
> > |---|---|
> > | F | already in the tree, skip |
> > | G | already in the tree, skip |
>
> **MST edges**
>
> - (A, B) with weight 4
> - (A, C) with weight 3
> - (B, D) with weight 2
> - (D, E) with weight 6
> - (E, F) with weight 4
> - (F, G) with weight 3
> - (F, H) with weight 6
>
> Total weight = 4 + 3 + 2 + 6 + 4 + 3 + 6 = 28
>
> This is the same tree as Kruskal, weight **28** (the MST is unique).

### M3. Cut and cycle properties
(a) For the cut S = {A, B, C}, V − S = {D, …, H}: list the crossing edges and the light edge. Is it safe for A = {AC, AB}? (b) Which edge of the cycle C–D–E–C can never be in an MST? (c) If 10 is added to every edge weight, does the MST change? What if the weights are squared?

> [!success]- Solution
> **(a)** Crossing edges: B–D 2, C–D 7, C–E 8. The light edge is **B–D**. The cut respects A (AC and AB are both inside S), so by the cut property B–D is safe.
> **(b)** **C–E (8)**: it's the unique heaviest edge on that cycle (C–D 7, D–E 6).
> **(c)** No, in both cases. Kruskal depends only on the **order** of the weights, and adding a constant or squaring positive numbers preserves that order. (Shortest paths are different: adding a constant can change them.)

## Part B: MCQs

**N1.** Kruskal's running time with union-find (union by rank + path compression) is
(a) O(V²) (b) O(E lg V) (c) O(E + V lg V) (d) O(VE)
> [!success]- Answer
> **(b)**: dominated by the sort.

**N2.** Prim with a Fibonacci heap runs in
(a) O(E lg V) (b) O(V²) (c) O(E + V lg V) (d) O(V lg E)
> [!success]- Answer
> **(c)**

**N3.** Prim with an unsorted array (no heap) runs in
(a) O(V²) (b) O(E lg V) (c) O(V³) (d) O(E)
> [!success]- Answer
> **(a)**: best for dense graphs.

**N4.** An edge is **safe** for A if
(a) it is the lightest edge in G (b) it is a light edge crossing some cut that respects A (c) it has no endpoint in A (d) it is in every spanning tree
> [!success]- Answer
> **(b)**

**N5.** The unique heaviest edge on a cycle of G
(a) is in every MST (b) is in no MST (c) is in some MST (d) is the bottleneck of the MST
> [!success]- Answer
> **(b)**

**N6.** Kruskal decides whether an edge (u, v) forms a cycle using
(a) DFS (b) FIND-SET(u) = FIND-SET(v) (c) a min-heap (d) the edge's colour
> [!success]- Answer
> **(b)**

**N7.** In Prim, v.key for a vertex v still in Q holds
(a) δ(r, v) (b) the minimum weight of an edge joining v to the current tree (c) the degree of v (d) the weight of the MST so far
> [!success]- Answer
> **(b)**

**N8.** Prim and Dijkstra differ in that Prim sets
(a) v.key = u.key + w(u,v) (b) v.key = w(u,v) (c) v.key = min edge in G (d) nothing; they're identical
> [!success]- Answer
> **(b)**: Dijkstra uses v.d = u.d + w(u,v).

**N9.** Kruskal on a dense graph (E = Θ(V²)) runs in
(a) O(V²) (b) O(V² lg V) (c) O(V³) (d) O(V lg V)
> [!success]- Answer
> **(b)**

**N10.** The MST of a triangle with weights 1, 2, 3 has weight
(a) 3 (b) 4 (c) 5 (d) 6
> [!success]- Answer
> **(a)**: drop the 3.

**N11.** If all edge weights are distinct, the MST is
(a) unique (b) not necessarily unique (c) the shortest-path tree (d) a path
> [!success]- Answer
> **(a)**

**N12.** Can Prim and Kruskal handle negative edge weights?
(a) neither (b) only Kruskal (c) only Prim (d) both
> [!success]- Answer
> **(d)**: they only compare weights; nothing accumulates along paths.
