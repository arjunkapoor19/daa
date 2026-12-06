---
aliases: [Section B, Long Answer, 10 Mark Questions, Practice Problems]
tags: [daa, practice]
---
# Section B Practice: 10-Mark Problems
Back to [[00 Home]] · Quick-fire: [[2-Mark Questions]]

Fresh problems (not the textbook examples). Try each on paper, then open the solution. All answers were checked by running the algorithms in code.

> [!info] The prof's own format
> The worksheet-style sets match the prof's (a)/(b)/(c) + MCQ format more closely. Do those first: [[Set - Shortest Paths (worksheet style)]] · [[Set - DFS, Topo, SCC (worksheet style)]] · [[Set - MST (worksheet style)]] · [[Set - Flow and Matching (worksheet style)]]. The solved worksheets are [[WS1 Shortest Paths - Solutions]] and [[WS2 DFS, Topological Sort, SCC - Solutions]].

> [!tip] How to score full marks in Section B
> 1. **State the algorithm** (a pseudocode skeleton or the key steps) and its **complexity**.
> 2. **Show every iteration** in the matrix layout: the weight matrix W first, then the rows $d^{(0)}$, $\pi^{(0)}$, $d^{(1)}$, $\pi^{(1)}$, and so on (key rows for Prim). For Floyd-Warshall, write the full $D^{(k)}$ and $\Pi^{(k)}$ matrices after each k. See [[Bellman-Ford#The matrix method: d(k) and π(k)]].
> 3. **State your tie-breaking / edge order.**
> 4. **Give the final answer clearly** (distances + tree, flow + min cut, MST + weight).
> 5. Add **one line of justification**: why it's correct (cut property, max-flow min-cut, no negative cycle...).

---

## Problem 1: Dijkstra ([[Dijkstra's Algorithm]])
Directed graph, source A: A→B 4, A→C 2, C→B 1, B→D 5, C→D 8, C→E 10, D→E 2, D→F 6, E→F 2.
(a) Run Dijkstra, showing d after each extraction. (b) Give the shortest-path tree. (c) Why would it fail if C→B were −3 and B→C 1 were also added?

> [!success]- Solution
> **(a)** Row $d^{(k)}$ holds the d values after step k, which extracts one vertex and relaxes its out-edges. The Extracted column names that vertex, and $\pi^{(k)}$ is the parent row at the same moment.
>
> **W** (row = from, column = to)
>
> | | A | B | C | D | E | F |
> |---|---|---|---|---|---|---|
> | **A** | 0 | 4 | 2 | ∞ | ∞ | ∞ |
> | **B** | ∞ | 0 | ∞ | 5 | ∞ | ∞ |
> | **C** | ∞ | 1 | 0 | 8 | 10 | ∞ |
> | **D** | ∞ | ∞ | ∞ | 0 | 2 | 6 |
> | **E** | ∞ | ∞ | ∞ | ∞ | 0 | 2 |
> | **F** | ∞ | ∞ | ∞ | ∞ | ∞ | 0 |
>
> **The d rows** (bold marks a value that changed)
>
> | | Extracted | A | B | C | D | E | F |
> |---|---|---|---|---|---|---|---|
> | $d^{(0)}$ |  | 0 | ∞ | ∞ | ∞ | ∞ | ∞ |
> | $d^{(1)}$ | A | 0 | **4** | **2** | ∞ | ∞ | ∞ |
> | $d^{(2)}$ | C | 0 | **3** | 2 | **10** | **12** | ∞ |
> | $d^{(3)}$ | B | 0 | 3 | 2 | **8** | 12 | ∞ |
> | $d^{(4)}$ | D | 0 | 3 | 2 | 8 | **10** | **14** |
> | $d^{(5)}$ | E | 0 | 3 | 2 | 8 | 10 | **12** |
> | $d^{(6)}$ | F | 0 | 3 | 2 | 8 | 10 | 12 |
>
> **The π rows**
>
> | | Extracted | A | B | C | D | E | F |
> |---|---|---|---|---|---|---|---|
> | $\pi^{(0)}$ |  | NIL | NIL | NIL | NIL | NIL | NIL |
> | $\pi^{(1)}$ |  | NIL | A | A | NIL | NIL | NIL |
> | $\pi^{(2)}$ |  | NIL | C | A | C | C | NIL |
> | $\pi^{(3)}$ |  | NIL | C | A | B | C | NIL |
> | $\pi^{(4)}$ |  | NIL | C | A | B | D | D |
> | $\pi^{(5)}$ |  | NIL | C | A | B | D | E |
> | $\pi^{(6)}$ |  | NIL | C | A | B | D | E |
>
> > [!example]- Working for step 1 (extract A, d(A) = 0)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | B | 0 + 4 = 4 < ∞, so d(B) = 4, π(B) = A |
> > | C | 0 + 2 = 2 < ∞, so d(C) = 2, π(C) = A |
>
> > [!example]- Working for step 2 (extract C, d(C) = 2)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | B | 2 + 1 = 3 < 4, so d(B) = 3, π(B) = C |
> > | D | 2 + 8 = 10 < ∞, so d(D) = 10, π(D) = C |
> > | E | 2 + 10 = 12 < ∞, so d(E) = 12, π(E) = C |
>
> > [!example]- Working for step 3 (extract B, d(B) = 3)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | D | 3 + 5 = 8 < 10, so d(D) = 8, π(D) = B |
>
> > [!example]- Working for step 4 (extract D, d(D) = 8)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | E | 8 + 2 = 10 < 12, so d(E) = 10, π(E) = D |
> > | F | 8 + 6 = 14 < ∞, so d(F) = 14, π(F) = D |
>
> > [!example]- Working for step 5 (extract E, d(E) = 10)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | F | 10 + 2 = 12 < 14, so d(F) = 12, π(F) = E |
>
> > [!example]- Working for step 6 (extract F, d(F) = 12)
> > No out-edges to relax.
>
> The answer is the last row. **d:** A 0, B 3, C 2, D 8, E 10, F 12.
>
> **(b) Tree:** C←A, B←C, D←B, E←D, F←E (path A→C→B→D→E→F).
>
> **(c)** Adding B→C 1 with C→B −3 creates the cycle C→B→C of weight −2, a negative cycle, so shortest paths are undefined. Even without the cycle, Dijkstra's greedy finalisation assumes non-negative weights. Use [[Bellman-Ford]], which would report FALSE here.

---

## Problem 2: Max flow with Edmonds-Karp ([[Edmonds-Karp]], [[Max-Flow Min-Cut Theorem]])
s→a 10, s→c 10, a→b 4, a→c 2, a→d 8, c→d 9, d→b 6, b→t 10, d→t 10.
Find the max flow with Edmonds-Karp. Show each augmenting path, then find a min cut.

> [!success]- Solution
> BFS order of neighbours: s, a, b, c, d, t.
>
> | # | Augmenting path (fewest edges) | Residual capacities | Bottleneck | Total |
> |---|---|---|---|---|
> | 1 | s→a→b→t | 10, 4, 10 | 4 | 4 |
> | 2 | s→a→d→t | 6, 8, 10 | 6 | 10 |
> | 3 | s→c→d→t | 10, 9, 4 | 4 | 14 |
> | 4 | s→c→d→b→t | 6, 5, 6, 6 | 5 | **19** |
>
> After step 4, s→a is saturated (10/10) and c→d is saturated (9/9). From s you can only reach c, so there's no augmenting path.
> **Max flow = 19.** Final flow: sa 10, sc 9, ab 4, ac 0, ad 6, cd 9, db 5, bt 9, dt 10.
> **Min cut:** S = {s, c}, T = {a, b, d, t}. Cut edges: s→a (10) + c→d (9) = **19** ✓. (a→c goes from T to S, so it isn't counted.) Max flow = min cut, so the flow is optimal.

---

## Problem 3: Floyd-Warshall ([[Floyd-Warshall]])
1→2 3, 1→4 7, 2→1 8, 2→3 2, 3→1 5, 3→4 1, 4→1 2. Compute $D^{(0)}..D^{(4)}$.

> [!success]- Solution
> $D^{(k)}(i,j)$ is the shortest distance from i to j when only vertices 1 to k may appear in the middle of the path. $\Pi^{(k)}(i,j)$ is the vertex just before j on that path. Bold marks an entry that changed at that k.
>
> **Start (k = 0): D(0) is W, Π(0) holds each edge's tail**
>
> | $D^{(0)}$ | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|
> | **1** | 0 | 3 | ∞ | 7 |
> | **2** | 8 | 0 | 2 | ∞ |
> | **3** | 5 | ∞ | 0 | 1 |
> | **4** | 2 | ∞ | ∞ | 0 |
>
> | $\Pi^{(0)}$ | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|
> | **1** | NIL | 1 | NIL | 1 |
> | **2** | 2 | NIL | 2 | NIL |
> | **3** | 3 | NIL | NIL | 3 |
> | **4** | 4 | NIL | NIL | NIL |
>
> **After k = 1 (vertex 1 may be in the middle of a path)**
>
> | $D^{(1)}$ | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|
> | **1** | 0 | 3 | ∞ | 7 |
> | **2** | 8 | 0 | 2 | **15** |
> | **3** | 5 | **8** | 0 | 1 |
> | **4** | 2 | **5** | ∞ | 0 |
>
> | $\Pi^{(1)}$ | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|
> | **1** | NIL | 1 | NIL | 1 |
> | **2** | 2 | NIL | 2 | **1** |
> | **3** | 3 | **1** | NIL | 3 |
> | **4** | 4 | **1** | NIL | NIL |
>
> > [!example]- Working for k = 1 (entries that changed)
> > | Entry | Calculation | New parent |
> > |---|---|---|
> > | (2, 4) | d(2,4): d(2,1) + d(1,4) = 8 + 7 = 15 < ∞ | π(2,4) = π(1,4) = 1 |
> > | (3, 2) | d(3,2): d(3,1) + d(1,2) = 5 + 3 = 8 < ∞ | π(3,2) = π(1,2) = 1 |
> > | (4, 2) | d(4,2): d(4,1) + d(1,2) = 2 + 3 = 5 < ∞ | π(4,2) = π(1,2) = 1 |
>
> **After k = 2 (vertex 2 may be in the middle of a path)**
>
> | $D^{(2)}$ | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|
> | **1** | 0 | 3 | **5** | 7 |
> | **2** | 8 | 0 | 2 | 15 |
> | **3** | 5 | 8 | 0 | 1 |
> | **4** | 2 | 5 | **7** | 0 |
>
> | $\Pi^{(2)}$ | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|
> | **1** | NIL | 1 | **2** | 1 |
> | **2** | 2 | NIL | 2 | 1 |
> | **3** | 3 | 1 | NIL | 3 |
> | **4** | 4 | 1 | **2** | NIL |
>
> > [!example]- Working for k = 2 (entries that changed)
> > | Entry | Calculation | New parent |
> > |---|---|---|
> > | (1, 3) | d(1,3): d(1,2) + d(2,3) = 3 + 2 = 5 < ∞ | π(1,3) = π(2,3) = 2 |
> > | (4, 3) | d(4,3): d(4,2) + d(2,3) = 5 + 2 = 7 < ∞ | π(4,3) = π(2,3) = 2 |
>
> **After k = 3 (vertex 3 may be in the middle of a path)**
>
> | $D^{(3)}$ | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|
> | **1** | 0 | 3 | 5 | **6** |
> | **2** | **7** | 0 | 2 | **3** |
> | **3** | 5 | 8 | 0 | 1 |
> | **4** | 2 | 5 | 7 | 0 |
>
> | $\Pi^{(3)}$ | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|
> | **1** | NIL | 1 | 2 | **3** |
> | **2** | **3** | NIL | 2 | **3** |
> | **3** | 3 | 1 | NIL | 3 |
> | **4** | 4 | 1 | 2 | NIL |
>
> > [!example]- Working for k = 3 (entries that changed)
> > | Entry | Calculation | New parent |
> > |---|---|---|
> > | (1, 4) | d(1,4): d(1,3) + d(3,4) = 5 + 1 = 6 < 7 | π(1,4) = π(3,4) = 3 |
> > | (2, 1) | d(2,1): d(2,3) + d(3,1) = 2 + 5 = 7 < 8 | π(2,1) = π(3,1) = 3 |
> > | (2, 4) | d(2,4): d(2,3) + d(3,4) = 2 + 1 = 3 < 15 | π(2,4) = π(3,4) = 3 |
>
> **After k = 4 (vertex 4 may be in the middle of a path)**
>
> | $D^{(4)}$ | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|
> | **1** | 0 | 3 | 5 | 6 |
> | **2** | **5** | 0 | 2 | 3 |
> | **3** | **3** | **6** | 0 | 1 |
> | **4** | 2 | 5 | 7 | 0 |
>
> | $\Pi^{(4)}$ | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|
> | **1** | NIL | 1 | 2 | 3 |
> | **2** | **4** | NIL | 2 | 3 |
> | **3** | **4** | 1 | NIL | 3 |
> | **4** | 4 | 1 | 2 | NIL |
>
> > [!example]- Working for k = 4 (entries that changed)
> > | Entry | Calculation | New parent |
> > |---|---|---|
> > | (2, 1) | d(2,1): d(2,4) + d(4,1) = 3 + 2 = 5 < 7 | π(2,1) = π(4,1) = 4 |
> > | (3, 1) | d(3,1): d(3,4) + d(4,1) = 1 + 2 = 3 < 5 | π(3,1) = π(4,1) = 4 |
> > | (3, 2) | d(3,2): d(3,4) + d(4,2) = 1 + 5 = 6 < 8 | π(3,2) = π(4,2) = 1 |
>
> All diagonal entries of $D^{(4)}$ are 0, so there's no negative cycle.

---

## Problem 4: Kruskal and Prim ([[Kruskal's Algorithm]], [[Prim's Algorithm]])
Undirected: A–B 7, A–D 5, B–C 8, B–D 9, B–E 7, C–E 5, D–E 15, D–F 6, E–F 8, E–G 9, F–G 11.

> [!success]- Solution
> **Kruskal** (sorted): A–D 5 ✅, C–E 5 ✅, D–F 6 ✅, A–B 7 ✅, B–E 7 ✅, B–C 8 ❌ (cycle B-E-C), E–F 8 ❌ (cycle), B–D 9 ❌, E–G 9 ✅ (6 edges, stop).
> **MST = {AD, CE, DF, AB, BE, EG}, weight 5+5+6+7+7+9 = 39.**
>
> **Prim from A.** Row $key^{(k)}$ holds every key after step k, which extracts one vertex and updates the keys of its neighbours. The Extracted column names that vertex, and $\pi^{(k)}$ is the parent row at the same moment.
>
> **W** (row = from, column = to)
>
> | | A | B | C | D | E | F | G |
> |---|---|---|---|---|---|---|---|
> | **A** | 0 | 7 | ∞ | 5 | ∞ | ∞ | ∞ |
> | **B** | 7 | 0 | 8 | 9 | 7 | ∞ | ∞ |
> | **C** | ∞ | 8 | 0 | ∞ | 5 | ∞ | ∞ |
> | **D** | 5 | 9 | ∞ | 0 | 15 | 6 | ∞ |
> | **E** | ∞ | 7 | 5 | 15 | 0 | 8 | 9 |
> | **F** | ∞ | ∞ | ∞ | 6 | 8 | 0 | 11 |
> | **G** | ∞ | ∞ | ∞ | ∞ | 9 | 11 | 0 |
>
> **The key rows** (bold marks a value that changed)
>
> | | Extracted | A | B | C | D | E | F | G |
> |---|---|---|---|---|---|---|---|---|
> | $key^{(0)}$ |  | 0 | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ |
> | $key^{(1)}$ | A | 0 | **7** | ∞ | **5** | ∞ | ∞ | ∞ |
> | $key^{(2)}$ | D | 0 | 7 | ∞ | 5 | **15** | **6** | ∞ |
> | $key^{(3)}$ | F | 0 | 7 | ∞ | 5 | **8** | 6 | **11** |
> | $key^{(4)}$ | B | 0 | 7 | **8** | 5 | **7** | 6 | 11 |
> | $key^{(5)}$ | E | 0 | 7 | **5** | 5 | 7 | 6 | **9** |
> | $key^{(6)}$ | C | 0 | 7 | 5 | 5 | 7 | 6 | 9 |
> | $key^{(7)}$ | G | 0 | 7 | 5 | 5 | 7 | 6 | 9 |
>
> **The π rows**
>
> | | Extracted | A | B | C | D | E | F | G |
> |---|---|---|---|---|---|---|---|---|
> | $\pi^{(0)}$ |  | NIL | NIL | NIL | NIL | NIL | NIL | NIL |
> | $\pi^{(1)}$ |  | NIL | A | NIL | A | NIL | NIL | NIL |
> | $\pi^{(2)}$ |  | NIL | A | NIL | A | D | D | NIL |
> | $\pi^{(3)}$ |  | NIL | A | NIL | A | F | D | F |
> | $\pi^{(4)}$ |  | NIL | A | B | A | B | D | F |
> | $\pi^{(5)}$ |  | NIL | A | E | A | B | D | E |
> | $\pi^{(6)}$ |  | NIL | A | E | A | B | D | E |
> | $\pi^{(7)}$ |  | NIL | A | E | A | B | D | E |
>
> > [!example]- Working for step 1 (extract A, key(A) = 0)
> > | Neighbour | Check |
> > |---|---|
> > | B | 7 < ∞, so key(B) = 7, π(B) = A |
> > | D | 5 < ∞, so key(D) = 5, π(D) = A |
>
> > [!example]- Working for step 2 (extract D, key(D) = 5)
> > | Neighbour | Check |
> > |---|---|
> > | A | already in the tree, skip |
> > | B | 9, not < 7 |
> > | E | 15 < ∞, so key(E) = 15, π(E) = D |
> > | F | 6 < ∞, so key(F) = 6, π(F) = D |
>
> > [!example]- Working for step 3 (extract F, key(F) = 6)
> > | Neighbour | Check |
> > |---|---|
> > | D | already in the tree, skip |
> > | E | 8 < 15, so key(E) = 8, π(E) = F |
> > | G | 11 < ∞, so key(G) = 11, π(G) = F |
>
> > [!example]- Working for step 4 (extract B, key(B) = 7)
> > | Neighbour | Check |
> > |---|---|
> > | A | already in the tree, skip |
> > | C | 8 < ∞, so key(C) = 8, π(C) = B |
> > | D | already in the tree, skip |
> > | E | 7 < 8, so key(E) = 7, π(E) = B |
>
> > [!example]- Working for step 5 (extract E, key(E) = 7)
> > | Neighbour | Check |
> > |---|---|
> > | B | already in the tree, skip |
> > | C | 5 < 8, so key(C) = 5, π(C) = E |
> > | D | already in the tree, skip |
> > | F | already in the tree, skip |
> > | G | 9 < 11, so key(G) = 9, π(G) = E |
>
> > [!example]- Working for step 6 (extract C, key(C) = 5)
> > | Neighbour | Check |
> > |---|---|
> > | B | already in the tree, skip |
> > | E | already in the tree, skip |
>
> > [!example]- Working for step 7 (extract G, key(G) = 9)
> > | Neighbour | Check |
> > |---|---|
> > | E | already in the tree, skip |
> > | F | already in the tree, skip |
>
> **MST edges**
>
> - (A, B) with weight 7
> - (E, C) with weight 5
> - (A, D) with weight 5
> - (B, E) with weight 7
> - (D, F) with weight 6
> - (E, G) with weight 9
>
> Total weight = 7 + 5 + 5 + 7 + 6 + 9 = 39
>
> Same weight as Kruskal, **39** ✓.
>
> Correctness: each added edge is a light edge crossing a cut that respects the current A (cut property, Theorem 21.1).

---

## Problem 5: Strongly connected components ([[Strongly Connected Components]])
1→2, 2→3, 3→1, 3→4, 4→5, 5→6, 6→4, 7→6, 7→8, 8→7. Run the SCC algorithm (DFS in increasing vertex order).

> [!success]- Solution
> **DFS on G:** 1 (1/12), 2 (2/11), 3 (3/10), 4 (4/9), 5 (5/8), 6 (6/7), 7 (13/16), 8 (14/15).
> **Decreasing f:** 7, 8, 1, 2, 3, 4, 5, 6.
> **$G^T$:** 1→3, 2→1, 3→2, 4→3, 4→6, 5→4, 6→5, 6→7, 7→8, 8→7.
> **DFS on $G^T$** in that order: from 7, reach {7, 8}. From 1, reach {1, 3, 2}. From 4, reach {4, 6, 5} (6→7 is already visited).
> **SCCs: {7, 8}, {1, 2, 3}, {4, 5, 6}.** Component DAG: {1,2,3} → {4,5,6} ← {7,8}.

---

## Problem 6: Bellman-Ford with a negative cycle ([[Bellman-Ford]])
Vertices s, a, b, c. Edges in order: (s,a) 1, (s,c) 5, (a,b) 2, (b,c) −4, (c,a) 1.

> [!success]- Solution
> Row $d^{(k)}$ is the shortest distance from s using at most k edges. Each entry of row k comes from row k − 1 only, by reading column v of W. |V| = 4, so the rows run to $d^{(3)}$, and $d^{(4)}$ is the check row.
>
> The matrix method reads the columns of W, so it doesn't use the given edge order. Relaxing the edges in that order gives different middle rows but the same verdict.
>
> **W** (row = from, column = to)
>
> | | s | a | b | c |
> |---|---|---|---|---|
> | **s** | 0 | 1 | ∞ | 5 |
> | **a** | ∞ | 0 | 2 | ∞ |
> | **b** | ∞ | ∞ | 0 | −4 |
> | **c** | ∞ | 1 | ∞ | 0 |
>
> **The d rows** (bold marks a value that changed)
>
> | | s | a | b | c |
> |---|---|---|---|---|
> | $d^{(0)}$ | 0 | ∞ | ∞ | ∞ |
> | $d^{(1)}$ | 0 | **1** | ∞ | **5** |
> | $d^{(2)}$ | 0 | 1 | **3** | 5 |
> | $d^{(3)}$ | 0 | 1 | 3 | **−1** |
>
> **The π rows**
>
> | | s | a | b | c |
> |---|---|---|---|---|
> | $\pi^{(0)}$ | NIL | NIL | NIL | NIL |
> | $\pi^{(1)}$ | NIL | s | NIL | s |
> | $\pi^{(2)}$ | NIL | s | a | s |
> | $\pi^{(3)}$ | NIL | s | a | b |
>
> > [!example]- Working for k = 1 (from d(0) = 0, ∞, ∞, ∞)
> > | v | Column v of W, plus the previous row | $d^{(1)}(v)$ | $\pi^{(1)}(v)$ |
> > |---|---|---|---|
> > | s | old 0 | 0 | NIL |
> > | a | old ∞; from s: 0 + 1 = 1; from c: ∞ + 1 = ∞ | **1** | s |
> > | b | old ∞; from a: ∞ + 2 = ∞ | ∞ | NIL |
> > | c | old ∞; from s: 0 + 5 = 5; from b: ∞ + (−4) = ∞ | **5** | s |
>
> > [!example]- Working for k = 2 (from d(1) = 0, 1, ∞, 5)
> > | v | Column v of W, plus the previous row | $d^{(2)}(v)$ | $\pi^{(2)}(v)$ |
> > |---|---|---|---|
> > | s | old 0 | 0 | NIL |
> > | a | old 1; from s: 0 + 1 = 1; from c: 5 + 1 = 6 | 1 | s |
> > | b | old ∞; from a: 1 + 2 = 3 | **3** | a |
> > | c | old 5; from s: 0 + 5 = 5; from b: ∞ + (−4) = ∞ | 5 | s |
>
> > [!example]- Working for k = 3 (from d(2) = 0, 1, 3, 5)
> > | v | Column v of W, plus the previous row | $d^{(3)}(v)$ | $\pi^{(3)}(v)$ |
> > |---|---|---|---|
> > | s | old 0 | 0 | NIL |
> > | a | old 1; from s: 0 + 1 = 1; from c: 5 + 1 = 6 | 1 | s |
> > | b | old 3; from a: 1 + 2 = 3 | 3 | a |
> > | c | old 5; from s: 0 + 5 = 5; from b: 3 + (−4) = −1 | **−1** | b |
>
> > [!example]- Check row k = 4 (from d(3) = 0, 1, 3, −1)
> > | v | Column v of W, plus the previous row | $d^{(4)}(v)$ |
> > |---|---|---|
> > | s | old 0 | 0 |
> > | a | old 1; from s: 0 + 1 = 1; from c: −1 + 1 = 0 | **0** |
> > | b | old 3; from a: 1 + 2 = 3 | 3 |
> > | c | old −1; from s: 0 + 5 = 5; from b: 3 + (−4) = −1 | −1 |
> >
> > $d^{(4)}$ is smaller than $d^{(3)}$ at a, so a negative cycle is reachable from s. The answer is FALSE.
>
> **Check:** $d^{(4)}(a) = 0$ is smaller than $d^{(3)}(a) = 1$, because c→a gives −1 + 1 = 0. An edge can still be relaxed, so Bellman-Ford **returns FALSE**. The negative cycle is a→b→c→a with weight 2 − 4 + 1 = **−1**.

---

## Problem 7: Gale-Shapley ([[Stable Marriage]])
Proposers A, B, C, D and responders W, X, Y, Z.

| | 1st | 2nd | 3rd | 4th |
|---|---|---|---|---|
| A | W | X | Y | Z |
| B | W | Y | X | Z |
| C | X | W | Z | Y |
| D | W | X | Y | Z |
| **W** | C | D | A | B |
| **X** | A | B | D | C |
| **Y** | D | C | B | A |
| **Z** | B | A | C | D |

> [!success]- Solution
> Free proposers are processed from a queue (A, B, C, D, ...):
> 1. A→W: accept (A,W)
> 2. B→W: W prefers A to B, so reject
> 3. C→X: accept (C,X)
> 4. D→W: W prefers D to A, so accept (D,W) and A is free
> 5. B→Y: accept (B,Y)
> 6. A→X: X prefers A to C, so accept (A,X) and C is free
> 7. C→W: W prefers C to D, so accept (C,W) and D is free
> 8. D→X: X prefers A, so reject
> 9. D→Y: Y prefers D to B, so accept (D,Y) and B is free
> 10. B→X: X prefers A, so reject
> 11. B→Z: accept (B,Z)
>
> **Result: A–X, B–Z, C–W, D–Y.** 11 proposals (≤ n² = 16).
> Stability check (for each proposer, look at every responder they prefer to their partner):
> - A got X (2nd). A prefers W, but W has C, her 1st choice.
> - B got Z (4th). B prefers W, Y, X: W has C, Y has D, X has A. Each of them ranks her partner above B.
> - C got W (2nd). C prefers X, but X has A, whom she ranks above C.
> - D got Y (3rd). D prefers W and X: W has C (above D), X has A (above D).
>
> **No blocking pair**, so the matching is stable.

---

## Problem 8: Hopcroft-Karp ([[Hopcroft-Karp]])
L = {1..5}, R = {a..e}. Edges: 1–a, 1–b, 2–a, 3–b, 3–c, 4–c, 4–d, 4–e, 5–d.

> [!success]- Solution
> **Phase 1** (M = ∅): shortest augmenting paths have length 1. A maximal vertex-disjoint set (greedy by L order): 1–a, 3–b, 4–c, 5–d (2–a is blocked). M = {1a, 3b, 4c, 5d}, size 4.
> **Phase 2:** free vertices 2 ∈ L and e ∈ R. BFS layers: L0 {2} → R1 {a} → L2 {1} → R3 {b} → L4 {3} → R5 {c} → L6 {4} → R7 {d, e}. e is free.
> Path **2–a–1–b–3–c–4–e** (length 7). M ⊕ P = **{2a, 1b, 3c, 4e, 5d}**, size 5, which is perfect.
> **Phase 3:** no free vertices, so stop. **Maximum matching size 5.**

---

## Problem 9: Huffman ([[Huffman Codes]])
p:40, q:25, r:15, s:10, t:6, u:4. Build the tree, give the codes and the total cost.

> [!success]- Solution
> Merges: u4 + t6 = 10; s10 + (10) = 20; r15 + 20 = 35; q25 + 35 = 60; p40 + 60 = 100.
> Codes (left = 0): p 0, q 10, r 110, s 1110, u 11110, t 11111.
> **Cost = 40·1 + 25·2 + 15·3 + 10·4 + 4·5 + 6·5 = 225** (fixed-length would be 3 × 100 = 300).

---

## Problem 10: Proof-style questions
> [!success]- (a) Prove the cut property
> See [[Minimum Spanning Tree#Definitions]]: exchange (x,y) on the T-path from u to v for the light edge (u,v).

> [!success]- (b) Prove Dijkstra's correctness
> See [[Dijkstra's Algorithm#Correctness (Theorem 22.6)]]. Use the first vertex u with wrong d, and y = the first vertex on its shortest path outside S.

> [!success]- (c) Prove the max-flow min-cut theorem
> See [[Max-Flow Min-Cut Theorem]]: (1)⇒(2)⇒(3)⇒(1), with S = the vertices reachable in $G_f$.

> [!success]- (d) Prove Gale-Shapley gives a stable matching
> See [[Stable Marriage#Properties (all are 2-mark material)]].

> [!success]- (e) Prove that $M\oplus P$ increases the matching size by 1
> P alternates with one more non-M edge than M edges, and both endpoints are unmatched. Flipping keeps each vertex's degree ≤ 1 and gains one edge. See [[Hopcroft-Karp]].

---

## If DP/greedy are post-midsem, also practise
- [[Matrix Chain Multiplication]]: p = ⟨5, 4, 6, 2, 7⟩ → **158**, $((A_1(A_2A_3))A_4)$
- [[Longest Common Subsequence]]: ACGTAB / GTXAYB → **GTAB**
- [[Optimal Binary Search Tree]]: p = (.3, .2, .1), q = (.1, .1, .1, .1) → **2.2**, root $k_2$
- [[Activity Selection]]: the 11-activity table → {a1, a4, a8, a11}
