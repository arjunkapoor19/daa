---
aliases: [Flow Practice Set, Matching Practice Set]
tags: [daa, practice, ch24, ch25]
---
# Practice Set: Max Flow and Bipartite Matching (worksheet pattern)
Back to [[00 Home]]
Notes: [[Flow Networks]] · [[Ford-Fulkerson]] · [[Edmonds-Karp]] · [[Max-Flow Min-Cut Theorem]] · [[Bipartite Matching via Max Flow]] · [[Hopcroft-Karp]] · [[Stable Marriage]]

Same pattern as the worksheets. All answers were checked in code.

## Part A: Subjective problems

### F1. Edmonds-Karp
Network: s→a 8, s→b 7, a→b 2, a→c 6, b→d 8, c→b 3, c→t 5, d→c 4, d→t 9.
(a) Run Edmonds-Karp (BFS explores neighbours alphabetically). For each iteration give the path, the residual capacities along it and the bottleneck. (b) Give the final flow on every edge and check conservation at b. (c) Find a minimum cut and verify max-flow = min-cut.

> [!success]- Solution
> **(a)**
> | # | Shortest augmenting path | Residual capacities | Bottleneck | \|f\| |
> |---|---|---|---|---|
> | 1 | s→a→c→t | 8, 6, 5 | 5 | 5 |
> | 2 | s→b→d→t | 7, 8, 9 | 7 | 12 |
> | 3 | s→a→b→d→t | 3, 2, 1, 2 | 1 | **13** |
>
> After step 3, the residual network from s reaches {s, a, b, c} only: b→d is saturated (8/8) and c→t is saturated (5/5). So there is no augmenting path.
> **(b)** sa 6, sb 7, ab 1, ac 5, bd 8, cb 0, ct 5, dc 0, dt 8. At b: in = 7 + 1 + 0 = 8 = out 8 ✓.
> **(c)** S = {s, a, b, c}, T = {d, t}. The cut edges are b→d 8 and c→t 5, total **13** = |f| ✓. (d→c goes from T to S and doesn't count.)

### F2. Ford-Fulkerson and the residual network
Network: s→a 2, s→b 1, a→b 2, a→t 1, b→t 2.
(a) Suppose the first augmenting path is s→a→b→t. Push the maximum amount and draw the residual network. (b) Find the next augmenting path. Which edge in it is a backward edge? (c) What is the max flow? Name a min cut.

> [!success]- Solution
> **(a)** The bottleneck is min(2, 2, 2) = 2. The residual edges are: s→b 1, a→t 1, and the reverse edges **a→s 2, b→a 2, t→b 2**. (s→a, a→b and b→t are saturated, so they have no forward residual.)
> **(b)** **s → b → a → t**, bottleneck min(1, 2, 1) = 1. **b→a is the backward edge**: it cancels 1 unit of the flow on a→b.
> Final flow: sa 2, sb 1, ab 1, at 1, bt 2.
> **(c)** Max flow **3**. Min cut: ({s}, rest), with capacity 2 + 1 = 3. ({s, a, b}, {t}) also has capacity 1 + 2 = 3.

### F3. Bipartite matching
L = {1, 2, 3, 4}, R = {a, b, c, d}. Edges: 1–a, 1–b, 2–a, 3–c, 4–c, 4–d.
(a) Build the flow network used to find a maximum matching. (b) Run Hopcroft-Karp. Phase 1 picks vertex-disjoint length-1 paths greedily in L order. (c) Is a maximal matching always maximum? Use phase 1 to answer.

> [!success]- Solution
> **(a)** Add a source s with s→1, s→2, s→3, s→4, and a sink t with a→t, b→t, c→t, d→t. Direct each edge from L to R. All capacities are 1. Max flow = max matching (by the integrality theorem).
> **(b)** Phase 1: 1–a, then 2 is blocked (a is taken), 3–c, 4–d. M = {1a, 3c, 4d}, |M| = 3. The free vertices are 2 ∈ L and b ∈ R.
> Phase 2: BFS from 2: 2 →(non-M) a →(M) 1 →(non-M) b, which is free. Augmenting path **2–a–1–b** (length 3). M ⊕ P = **{2a, 1b, 3c, 4d}**, size 4, which is perfect.
> Phase 3: no free vertices, so stop.
> **(c)** **No.** After phase 1, M was maximal (no edge can be added) but had size 3 < 4. Hopcroft-Karp's phases only guarantee a *maximal* set of shortest augmenting paths.

### F4. Stable marriage
Proposers A, B, C and responders X, Y, Z.

| | 1st | 2nd | 3rd |
|---|---|---|---|
| A | X | Y | Z |
| B | Y | Z | X |
| C | Z | X | Y |
| **X** | B | C | A |
| **Y** | C | A | B |
| **Z** | A | B | C |

(a) Run Gale-Shapley with A, B, C proposing. (b) Run it with X, Y, Z proposing. (c) Show that {A–Y, B–Z, C–X} is also stable. What does this say about uniqueness and optimality?

> [!success]- Solution
> **(a)** A→X, B→Y, C→Z: everyone is accepted immediately. **{A–X, B–Y, C–Z}**, and every proposer gets their 1st choice.
> **(b)** X→B, Y→C, Z→A: all accepted. **{X–B, Y–C, Z–A}**, and every responder gets their 1st choice.
> **(c)** Check each person against every partner they prefer to their own:
> - A has Y and prefers X, but X has C, whom she ranks above A.
> - B has Z and prefers Y, but Y has A, whom she ranks above B.
> - C has X and prefers Z, but Z has B, whom she ranks above C.
> - X has C and prefers B, but B has Z, whom he ranks above X.
> - Y has A and prefers C, but C has X, whom he ranks above Y.
> - Z has B and prefers A, but A has Y, whom he ranks above Z.
>
> No blocking pair, so it's **stable**. This instance has **3 stable matchings**, so the stable matching isn't unique. Gale-Shapley returns the **proposer-optimal** one: (a) is best for A, B, C and worst for X, Y, Z, and (b) is the reverse.

## Part B: MCQs

**G1.** Edmonds-Karp runs in
(a) O(E\|f*\|) (b) O(VE²) (c) O(V²E²) (d) O(√V E)
> [!success]- Answer
> **(b)**

**G2.** Ford-Fulkerson with integer capacities runs in
(a) O(E\|f*\|) (b) O(VE) (c) O(V³) (d) it may never terminate
> [!success]- Answer
> **(a)**: (d) only applies with irrational capacities.

**G3.** Edge (u,v) has c = 5 and f = 3. In $G_f$, c_f(u,v) and c_f(v,u) are
(a) 2 and 3 (b) 3 and 2 (c) 5 and 3 (d) 2 and 0
> [!success]- Answer
> **(a)**

**G4.** The capacity of a cut (S, T) counts
(a) all edges between S and T (b) only edges from S to T (c) only edges from T to S (d) S→T capacity minus T→S capacity
> [!success]- Answer
> **(b)**

**G5.** For any flow f and any cut (S, T), the net flow across the cut equals
(a) c(S,T) (b) \|f\| (c) 0 (d) \|f\| − c(S,T)
> [!success]- Answer
> **(b)**: Lemma 24.4.

**G6.** Which is NOT equivalent to "f is a maximum flow"?
(a) $G_f$ has no augmenting path (b) \|f\| = c(S,T) for some cut (c) every edge is saturated (d) none of these; all are equivalent
> [!success]- Answer
> **(c)**: a max flow need not saturate every edge.

**G7.** The number of augmentations performed by Edmonds-Karp is
(a) O(V) (b) O(E) (c) O(VE) (d) O(\|f*\|)
> [!success]- Answer
> **(c)**

**G8.** Maximum bipartite matching via Ford-Fulkerson runs in
(a) O(VE) (b) O(VE²) (c) O(√V E) (d) O(V³)
> [!success]- Answer
> **(a)**: \|f*\| ≤ V/2.

**G9.** Hopcroft-Karp runs in
(a) O(VE) (b) O(√V E) (c) O(E lg V) (d) O(V²)
> [!success]- Answer
> **(b)**

**G10.** If P is an M-augmenting path, then \|M ⊕ P\| equals
(a) \|M\| (b) \|M\| + 1 (c) \|M\| − 1 (d) \|P\|
> [!success]- Answer
> **(b)**

**G11.** M is a maximum matching iff
(a) M is maximal (b) there is no M-augmenting path (c) M is perfect (d) \|M\| = \|V\|/2
> [!success]- Answer
> **(b)**: Berge's theorem.

**G12.** Gale-Shapley with n proposers makes at most
(a) n proposals (b) 2n (c) n² (d) n!
> [!success]- Answer
> **(c)**

**G13.** The matching returned by Gale-Shapley is
(a) optimal for the responders (b) optimal for the proposers (c) the unique stable matching (d) possibly unstable
> [!success]- Answer
> **(b)**

**G14.** CLRS 4e handles a pair of antiparallel edges (u,v) and (v,u) by
(a) deleting one (b) merging them into one edge (c) adding a new vertex to split one of them (d) giving one a negative capacity
> [!success]- Answer
> **(c)**
