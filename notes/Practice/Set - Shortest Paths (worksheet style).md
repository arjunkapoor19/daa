---
aliases: [Shortest Paths Practice Set 2, SP Set 2]
tags: [daa, practice, ch22, ch23]
---
# Practice Set: Shortest Paths (same pattern as Worksheet 1)
Back to [[00 Home]] · Solved original: [[WS1 Shortest Paths - Solutions]]
Notes: [[Dijkstra's Algorithm]] · [[Bellman-Ford]] · [[DAG Shortest Paths]] · [[Floyd-Warshall]] · [[APSP via Matrix Multiplication and Johnson]]

New numbers, same question types. Every answer was checked in code. Do it on paper first.

## Part A: Subjective problems

### P1. Dijkstra
Vertices {s, a, b, c, d, e}. Edges: s→a 7, s→b 2, b→a 3, b→c 8, a→c 1, a→d 6, c→d 2, c→e 7, d→e 3, e→a 1.
(a) Run Dijkstra from s. Show the extraction order and d, π after each extraction. (b) Draw the shortest-paths tree. (c) Add a vertex f with edges s→f 10 and f→a −6 (still no negative cycle). Re-run Dijkstra and show which d values come out wrong.

> [!success]- Solution
> **(a)** Every trace in these solutions uses the class matrix method from [[Bellman-Ford#The matrix method: d(k) and π(k)]]: W first, then $d^{(0)}$ and $\pi^{(0)}$, then one d row and one π row per step. For Dijkstra, step k extracts the unextracted vertex with the smallest d and relaxes its out-edges, so $d^{(k)}$ is d after the k-th extraction and the Extracted column gives the order.
>
> **W** (row = from, column = to)
>
> | | s | a | b | c | d | e |
> |---|---|---|---|---|---|---|
> | **s** | 0 | 7 | 2 | ∞ | ∞ | ∞ |
> | **a** | ∞ | 0 | ∞ | 1 | 6 | ∞ |
> | **b** | ∞ | 3 | 0 | 8 | ∞ | ∞ |
> | **c** | ∞ | ∞ | ∞ | 0 | 2 | 7 |
> | **d** | ∞ | ∞ | ∞ | ∞ | 0 | 3 |
> | **e** | ∞ | 1 | ∞ | ∞ | ∞ | 0 |
>
> **The d rows** (bold marks a value that changed)
>
> | | Extracted | s | a | b | c | d | e |
> |---|---|---|---|---|---|---|---|
> | $d^{(0)}$ |  | 0 | ∞ | ∞ | ∞ | ∞ | ∞ |
> | $d^{(1)}$ | s | 0 | **7** | **2** | ∞ | ∞ | ∞ |
> | $d^{(2)}$ | b | 0 | **5** | 2 | **10** | ∞ | ∞ |
> | $d^{(3)}$ | a | 0 | 5 | 2 | **6** | **11** | ∞ |
> | $d^{(4)}$ | c | 0 | 5 | 2 | 6 | **8** | **13** |
> | $d^{(5)}$ | d | 0 | 5 | 2 | 6 | 8 | **11** |
> | $d^{(6)}$ | e | 0 | 5 | 2 | 6 | 8 | 11 |
>
> **The π rows**
>
> | | Extracted | s | a | b | c | d | e |
> |---|---|---|---|---|---|---|---|
> | $\pi^{(0)}$ |  | NIL | NIL | NIL | NIL | NIL | NIL |
> | $\pi^{(1)}$ |  | NIL | s | s | NIL | NIL | NIL |
> | $\pi^{(2)}$ |  | NIL | b | s | b | NIL | NIL |
> | $\pi^{(3)}$ |  | NIL | b | s | a | a | NIL |
> | $\pi^{(4)}$ |  | NIL | b | s | a | c | c |
> | $\pi^{(5)}$ |  | NIL | b | s | a | c | d |
> | $\pi^{(6)}$ |  | NIL | b | s | a | c | d |
>
> > [!example]- Working for step 1 (extract s, d(s) = 0)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | a | 0 + 7 = 7 < ∞, so d(a) = 7, π(a) = s |
> > | b | 0 + 2 = 2 < ∞, so d(b) = 2, π(b) = s |
>
> > [!example]- Working for step 2 (extract b, d(b) = 2)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | a | 2 + 3 = 5 < 7, so d(a) = 5, π(a) = b |
> > | c | 2 + 8 = 10 < ∞, so d(c) = 10, π(c) = b |
>
> > [!example]- Working for step 3 (extract a, d(a) = 5)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | c | 5 + 1 = 6 < 10, so d(c) = 6, π(c) = a |
> > | d | 5 + 6 = 11 < ∞, so d(d) = 11, π(d) = a |
>
> > [!example]- Working for step 4 (extract c, d(c) = 6)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | d | 6 + 2 = 8 < 11, so d(d) = 8, π(d) = c |
> > | e | 6 + 7 = 13 < ∞, so d(e) = 13, π(e) = c |
>
> > [!example]- Working for step 5 (extract d, d(d) = 8)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | e | 8 + 3 = 11 < 13, so d(e) = 11, π(e) = d |
>
> > [!example]- Working for step 6 (extract e, d(e) = 11)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | a | 11 + 1 = 12, not < 5 |
>
> **Order: s, b, a, c, d, e.** Final d from $d^{(6)}$: s 0, a 5, b 2, c 6, d 8, e 11.
> **(b)** s→b→a→c→d→e (tree edges sb, ba, ac, cd, de).
> **(c)** The same trace with f added:
>
> **W** (row = from, column = to)
>
> | | s | a | b | c | d | e | f |
> |---|---|---|---|---|---|---|---|
> | **s** | 0 | 7 | 2 | ∞ | ∞ | ∞ | 10 |
> | **a** | ∞ | 0 | ∞ | 1 | 6 | ∞ | ∞ |
> | **b** | ∞ | 3 | 0 | 8 | ∞ | ∞ | ∞ |
> | **c** | ∞ | ∞ | ∞ | 0 | 2 | 7 | ∞ |
> | **d** | ∞ | ∞ | ∞ | ∞ | 0 | 3 | ∞ |
> | **e** | ∞ | 1 | ∞ | ∞ | ∞ | 0 | ∞ |
> | **f** | ∞ | −6 | ∞ | ∞ | ∞ | ∞ | 0 |
>
> **The d rows** (bold marks a value that changed)
>
> | | Extracted | s | a | b | c | d | e | f |
> |---|---|---|---|---|---|---|---|---|
> | $d^{(0)}$ |  | 0 | ∞ | ∞ | ∞ | ∞ | ∞ | ∞ |
> | $d^{(1)}$ | s | 0 | **7** | **2** | ∞ | ∞ | ∞ | **10** |
> | $d^{(2)}$ | b | 0 | **5** | 2 | **10** | ∞ | ∞ | 10 |
> | $d^{(3)}$ | a | 0 | 5 | 2 | **6** | **11** | ∞ | 10 |
> | $d^{(4)}$ | c | 0 | 5 | 2 | 6 | **8** | **13** | 10 |
> | $d^{(5)}$ | d | 0 | 5 | 2 | 6 | 8 | **11** | 10 |
> | $d^{(6)}$ | f | 0 | **4** | 2 | 6 | 8 | 11 | 10 |
> | $d^{(7)}$ | e | 0 | 4 | 2 | 6 | 8 | 11 | 10 |
>
> **The π rows**
>
> | | Extracted | s | a | b | c | d | e | f |
> |---|---|---|---|---|---|---|---|---|
> | $\pi^{(0)}$ |  | NIL | NIL | NIL | NIL | NIL | NIL | NIL |
> | $\pi^{(1)}$ |  | NIL | s | s | NIL | NIL | NIL | s |
> | $\pi^{(2)}$ |  | NIL | b | s | b | NIL | NIL | s |
> | $\pi^{(3)}$ |  | NIL | b | s | a | a | NIL | s |
> | $\pi^{(4)}$ |  | NIL | b | s | a | c | c | s |
> | $\pi^{(5)}$ |  | NIL | b | s | a | c | d | s |
> | $\pi^{(6)}$ |  | NIL | f | s | a | c | d | s |
> | $\pi^{(7)}$ |  | NIL | f | s | a | c | d | s |
>
> > [!example]- Working for step 1 (extract s, d(s) = 0)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | a | 0 + 7 = 7 < ∞, so d(a) = 7, π(a) = s |
> > | b | 0 + 2 = 2 < ∞, so d(b) = 2, π(b) = s |
> > | f | 0 + 10 = 10 < ∞, so d(f) = 10, π(f) = s |
>
> > [!example]- Working for step 2 (extract b, d(b) = 2)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | a | 2 + 3 = 5 < 7, so d(a) = 5, π(a) = b |
> > | c | 2 + 8 = 10 < ∞, so d(c) = 10, π(c) = b |
>
> > [!example]- Working for step 3 (extract a, d(a) = 5)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | c | 5 + 1 = 6 < 10, so d(c) = 6, π(c) = a |
> > | d | 5 + 6 = 11 < ∞, so d(d) = 11, π(d) = a |
>
> > [!example]- Working for step 4 (extract c, d(c) = 6)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | d | 6 + 2 = 8 < 11, so d(d) = 8, π(d) = c |
> > | e | 6 + 7 = 13 < ∞, so d(e) = 13, π(e) = c |
>
> > [!example]- Working for step 5 (extract d, d(d) = 8)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | e | 8 + 3 = 11 < 13, so d(e) = 11, π(e) = d |
>
> > [!example]- Working for step 6 (extract f, d(f) = 10)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | a | 10 + (−6) = 4 < 5, so d(a) = 4, π(a) = f |
>
> > [!example]- Working for step 7 (extract e, d(e) = 11)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | a | 11 + 1 = 12, not < 4 |
>
> The extraction order becomes s, b, a, c, d, **f (10)**, e. When f is extracted in step 6, RELAX(f, a) sets a.d = 4. But a's out-edges were relaxed back when a.d was 5, and they're never relaxed again.
> **Dijkstra's output:** a 4 ✓, c **6**, d **8**, e **11**. **True values (Bellman-Ford):** a 4, c **5**, d **7**, e **10**. So c, d and e are wrong, each by 1.

### P2. Bellman-Ford
Vertices {s, a, b, c, d}. Edge order in every pass: (a,b,−2), (b,d,3), (c,b,−1), (c,d,5), (d,a,1), (s,a,3), (s,c,6), (a,c,4).
(a) Give d after each pass. When do the values stop changing? (b) TRUE or FALSE? Justify with the final check. (c) For what values of w(d,a) is there a negative-weight cycle? Identify the cycle.

> [!success]- Solution
> **(a)** For Bellman-Ford, step k is one round. Each entry $d^{(k)}(v)$ is the smallest of $d^{(k-1)}(v)$ and $d^{(k-1)}(u) + w(u,v)$ over the edges in column v of W, so it is the shortest distance from s using at most k edges. |V| = 5, so the rows run to $d^{(4)}$, and the last callout is the check row $d^{(5)}$.
>
> The matrix method computes each row from the previous row only, so the edge order above doesn't change the rows, and the final answer is the same as the pass-by-pass method gives.
>
> **W** (row = from, column = to)
>
> | | s | a | b | c | d |
> |---|---|---|---|---|---|
> | **s** | 0 | 3 | ∞ | 6 | ∞ |
> | **a** | ∞ | 0 | −2 | 4 | ∞ |
> | **b** | ∞ | ∞ | 0 | ∞ | 3 |
> | **c** | ∞ | ∞ | −1 | 0 | 5 |
> | **d** | ∞ | 1 | ∞ | ∞ | 0 |
>
> **The d rows** (bold marks a value that changed)
>
> | | s | a | b | c | d |
> |---|---|---|---|---|---|
> | $d^{(0)}$ | 0 | ∞ | ∞ | ∞ | ∞ |
> | $d^{(1)}$ | 0 | **3** | ∞ | **6** | ∞ |
> | $d^{(2)}$ | 0 | 3 | **1** | 6 | **11** |
> | $d^{(3)}$ | 0 | 3 | 1 | 6 | **4** |
> | $d^{(4)}$ | 0 | 3 | 1 | 6 | 4 |
>
> **The π rows**
>
> | | s | a | b | c | d |
> |---|---|---|---|---|---|
> | $\pi^{(0)}$ | NIL | NIL | NIL | NIL | NIL |
> | $\pi^{(1)}$ | NIL | s | NIL | s | NIL |
> | $\pi^{(2)}$ | NIL | s | a | s | c |
> | $\pi^{(3)}$ | NIL | s | a | s | b |
> | $\pi^{(4)}$ | NIL | s | a | s | b |
>
> > [!example]- Working for k = 1 (from d(0) = 0, ∞, ∞, ∞, ∞)
> > | v | Column v of W, plus the previous row | $d^{(1)}(v)$ | $\pi^{(1)}(v)$ |
> > |---|---|---|---|
> > | s | old 0 | 0 | NIL |
> > | a | old ∞; from s: 0 + 3 = 3; from d: ∞ + 1 = ∞ | **3** | s |
> > | b | old ∞; from a, c: both ∞ | ∞ | NIL |
> > | c | old ∞; from s: 0 + 6 = 6; from a: ∞ + 4 = ∞ | **6** | s |
> > | d | old ∞; from b, c: both ∞ | ∞ | NIL |
>
> > [!example]- Working for k = 2 (from d(1) = 0, 3, ∞, 6, ∞)
> > | v | Column v of W, plus the previous row | $d^{(2)}(v)$ | $\pi^{(2)}(v)$ |
> > |---|---|---|---|
> > | s | old 0 | 0 | NIL |
> > | a | old 3; from s: 0 + 3 = 3; from d: ∞ + 1 = ∞ | 3 | s |
> > | b | old ∞; from a: 3 + (−2) = 1; from c: 6 + (−1) = 5 | **1** | a |
> > | c | old 6; from s: 0 + 6 = 6; from a: 3 + 4 = 7 | 6 | s |
> > | d | old ∞; from b: ∞ + 3 = ∞; from c: 6 + 5 = 11 | **11** | c |
>
> > [!example]- Working for k = 3 (from d(2) = 0, 3, 1, 6, 11)
> > | v | Column v of W, plus the previous row | $d^{(3)}(v)$ | $\pi^{(3)}(v)$ |
> > |---|---|---|---|
> > | s | old 0 | 0 | NIL |
> > | a | old 3; from s: 0 + 3 = 3; from d: 11 + 1 = 12 | 3 | s |
> > | b | old 1; from a: 3 + (−2) = 1; from c: 6 + (−1) = 5 | 1 | a |
> > | c | old 6; from s: 0 + 6 = 6; from a: 3 + 4 = 7 | 6 | s |
> > | d | old 11; from b: 1 + 3 = 4; from c: 6 + 5 = 11 | **4** | b |
>
> > [!example]- Working for k = 4 (from d(3) = 0, 3, 1, 6, 4)
> > | v | Column v of W, plus the previous row | $d^{(4)}(v)$ | $\pi^{(4)}(v)$ |
> > |---|---|---|---|
> > | s | old 0 | 0 | NIL |
> > | a | old 3; from s: 0 + 3 = 3; from d: 4 + 1 = 5 | 3 | s |
> > | b | old 1; from a: 3 + (−2) = 1; from c: 6 + (−1) = 5 | 1 | a |
> > | c | old 6; from s: 0 + 6 = 6; from a: 3 + 4 = 7 | 6 | s |
> > | d | old 4; from b: 1 + 3 = 4; from c: 6 + 5 = 11 | 4 | b |
>
> > [!example]- Check row k = 5 (from d(4) = 0, 3, 1, 6, 4)
> > | v | Column v of W, plus the previous row | $d^{(5)}(v)$ |
> > |---|---|---|
> > | s | old 0 | 0 |
> > | a | old 3; from s: 0 + 3 = 3; from d: 4 + 1 = 5 | 3 |
> > | b | old 1; from a: 3 + (−2) = 1; from c: 6 + (−1) = 5 | 1 |
> > | c | old 6; from s: 0 + 6 = 6; from a: 3 + 4 = 7 | 6 |
> > | d | old 4; from b: 1 + 3 = 4; from c: 6 + 5 = 11 | 4 |
> >
> > $d^{(5)} = d^{(4)}$, so no negative cycle is reachable from s. The answer is TRUE.
>
> **The values stop changing after row 3.** Row 3 is the last row that changed (d drops from 11 to 4), and $d^{(4)}$ is the first row with no change. The pass-by-pass method with the given edge order settles after pass 2, because (a,b) and then (b,d) come in that order within one pass. The matrix method needs one row per edge of s→a→b→d.
> π from $\pi^{(4)}$: a = s, b = a, c = s, d = b.
> **(b) TRUE.** The check row $d^{(5)}$ (the last callout above) equals $d^{(4)}$ in every column. For example, column a gets 4 + 1 = 5 from d, which is above 3, and column b gets 6 + (−1) = 5 from c, which is above 1.
> **(c)** Cycles through (d,a): a→b→d→a = −2 + 3 + w = **1 + w**; a→c→b→d→a = 4 − 1 + 3 + w = 6 + w; a→c→d→a = 9 + w. The smallest is 1 + w, so **there's a negative cycle iff w(d,a) < −1**, namely **a → b → d → a**. (At w = −1 it weighs exactly 0, and BF still returns TRUE.)

### P3. Shortest and longest paths in a DAG
Vertices {P, Q, R, S, T, U}. Edges: P→Q 3, P→R 6, Q→R 2, Q→S 4, Q→T 7, R→S −3, R→U 5, S→T 1, S→U 6, T→U −2.
(a) Topological order + DAG-SHORTEST-PATHS from P (every d and π). (b) The critical (longest) path P→U and its length. (c) Why can't Dijkstra be used for (b) even after negating the weights?

> [!success]- Solution
> **(a)** Topological order: **P, Q, R, S, T, U**. For DAG-SHORTEST-PATHS, step k processes the k-th vertex of the topological order and relaxes its out-edges, so $d^{(k)}$ is d after that vertex is done.
>
> Topological order: P, Q, R, S, T, U
>
> **W** (row = from, column = to)
>
> | | P | Q | R | S | T | U |
> |---|---|---|---|---|---|---|
> | **P** | 0 | 3 | 6 | ∞ | ∞ | ∞ |
> | **Q** | ∞ | 0 | 2 | 4 | 7 | ∞ |
> | **R** | ∞ | ∞ | 0 | −3 | ∞ | 5 |
> | **S** | ∞ | ∞ | ∞ | 0 | 1 | 6 |
> | **T** | ∞ | ∞ | ∞ | ∞ | 0 | −2 |
> | **U** | ∞ | ∞ | ∞ | ∞ | ∞ | 0 |
>
> **The d rows** (bold marks a value that changed)
>
> | | Vertex | P | Q | R | S | T | U |
> |---|---|---|---|---|---|---|---|
> | $d^{(0)}$ |  | 0 | ∞ | ∞ | ∞ | ∞ | ∞ |
> | $d^{(1)}$ | P | 0 | **3** | **6** | ∞ | ∞ | ∞ |
> | $d^{(2)}$ | Q | 0 | 3 | **5** | **7** | **10** | ∞ |
> | $d^{(3)}$ | R | 0 | 3 | 5 | **2** | 10 | **10** |
> | $d^{(4)}$ | S | 0 | 3 | 5 | 2 | **3** | **8** |
> | $d^{(5)}$ | T | 0 | 3 | 5 | 2 | 3 | **1** |
> | $d^{(6)}$ | U | 0 | 3 | 5 | 2 | 3 | 1 |
>
> **The π rows**
>
> | | Vertex | P | Q | R | S | T | U |
> |---|---|---|---|---|---|---|---|
> | $\pi^{(0)}$ |  | NIL | NIL | NIL | NIL | NIL | NIL |
> | $\pi^{(1)}$ |  | NIL | P | P | NIL | NIL | NIL |
> | $\pi^{(2)}$ |  | NIL | P | Q | Q | Q | NIL |
> | $\pi^{(3)}$ |  | NIL | P | Q | R | Q | R |
> | $\pi^{(4)}$ |  | NIL | P | Q | R | S | S |
> | $\pi^{(5)}$ |  | NIL | P | Q | R | S | T |
> | $\pi^{(6)}$ |  | NIL | P | Q | R | S | T |
>
> > [!example]- Working for step 1 (process P, d(P) = 0)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | Q | 0 + 3 = 3 < ∞, so d(Q) = 3, π(Q) = P |
> > | R | 0 + 6 = 6 < ∞, so d(R) = 6, π(R) = P |
>
> > [!example]- Working for step 2 (process Q, d(Q) = 3)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | R | 3 + 2 = 5 < 6, so d(R) = 5, π(R) = Q |
> > | S | 3 + 4 = 7 < ∞, so d(S) = 7, π(S) = Q |
> > | T | 3 + 7 = 10 < ∞, so d(T) = 10, π(T) = Q |
>
> > [!example]- Working for step 3 (process R, d(R) = 5)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | S | 5 + (−3) = 2 < 7, so d(S) = 2, π(S) = R |
> > | U | 5 + 5 = 10 < ∞, so d(U) = 10, π(U) = R |
>
> > [!example]- Working for step 4 (process S, d(S) = 2)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | T | 2 + 1 = 3 < 10, so d(T) = 3, π(T) = S |
> > | U | 2 + 6 = 8 < 10, so d(U) = 8, π(U) = S |
>
> > [!example]- Working for step 5 (process T, d(T) = 3)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | U | 3 + (−2) = 1 < 8, so d(U) = 1, π(U) = T |
>
> > [!example]- Working for step 6 (process U, d(U) = 1)
> > No out-edges to relax.
>
> d from $d^{(6)}$: P 0, Q 3, R 5, S 2, T 3, U **1**. π from $\pi^{(6)}$: Q = P, R = Q, S = R, T = S, U = T. The path is P→Q→R→S→T→U = 3 + 2 − 3 + 1 − 2 = 1.
> **(b)** The trace below is DAG-SHORTEST-PATHS on the negated weights, so W holds −w(u,v). Negate every value in a d row to read it as a longest distance. The π rows need no change.
>
> Topological order: P, Q, R, S, T, U
>
> **W** (row = from, column = to)
>
> | | P | Q | R | S | T | U |
> |---|---|---|---|---|---|---|
> | **P** | 0 | −3 | −6 | ∞ | ∞ | ∞ |
> | **Q** | ∞ | 0 | −2 | −4 | −7 | ∞ |
> | **R** | ∞ | ∞ | 0 | 3 | ∞ | −5 |
> | **S** | ∞ | ∞ | ∞ | 0 | −1 | −6 |
> | **T** | ∞ | ∞ | ∞ | ∞ | 0 | 2 |
> | **U** | ∞ | ∞ | ∞ | ∞ | ∞ | 0 |
>
> **The d rows** (bold marks a value that changed)
>
> | | Vertex | P | Q | R | S | T | U |
> |---|---|---|---|---|---|---|---|
> | $d^{(0)}$ |  | 0 | ∞ | ∞ | ∞ | ∞ | ∞ |
> | $d^{(1)}$ | P | 0 | **−3** | **−6** | ∞ | ∞ | ∞ |
> | $d^{(2)}$ | Q | 0 | −3 | −6 | **−7** | **−10** | ∞ |
> | $d^{(3)}$ | R | 0 | −3 | −6 | −7 | −10 | **−11** |
> | $d^{(4)}$ | S | 0 | −3 | −6 | −7 | −10 | **−13** |
> | $d^{(5)}$ | T | 0 | −3 | −6 | −7 | −10 | −13 |
> | $d^{(6)}$ | U | 0 | −3 | −6 | −7 | −10 | −13 |
>
> **The π rows**
>
> | | Vertex | P | Q | R | S | T | U |
> |---|---|---|---|---|---|---|---|
> | $\pi^{(0)}$ |  | NIL | NIL | NIL | NIL | NIL | NIL |
> | $\pi^{(1)}$ |  | NIL | P | P | NIL | NIL | NIL |
> | $\pi^{(2)}$ |  | NIL | P | P | Q | Q | NIL |
> | $\pi^{(3)}$ |  | NIL | P | P | Q | Q | R |
> | $\pi^{(4)}$ |  | NIL | P | P | Q | Q | S |
> | $\pi^{(5)}$ |  | NIL | P | P | Q | Q | S |
> | $\pi^{(6)}$ |  | NIL | P | P | Q | Q | S |
>
> > [!example]- Working for step 1 (process P, d(P) = 0)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | Q | 0 + (−3) = −3 < ∞, so d(Q) = −3, π(Q) = P |
> > | R | 0 + (−6) = −6 < ∞, so d(R) = −6, π(R) = P |
>
> > [!example]- Working for step 2 (process Q, d(Q) = −3)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | R | −3 + (−2) = −5, not < −6 |
> > | S | −3 + (−4) = −7 < ∞, so d(S) = −7, π(S) = Q |
> > | T | −3 + (−7) = −10 < ∞, so d(T) = −10, π(T) = Q |
>
> > [!example]- Working for step 3 (process R, d(R) = −6)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | S | −6 + 3 = −3, not < −7 |
> > | U | −6 + (−5) = −11 < ∞, so d(U) = −11, π(U) = R |
>
> > [!example]- Working for step 4 (process S, d(S) = −7)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | T | −7 + (−1) = −8, not < −10 |
> > | U | −7 + (−6) = −13 < −11, so d(U) = −13, π(U) = S |
>
> > [!example]- Working for step 5 (process T, d(T) = −10)
> > | Out-edge to | Relaxation |
> > |---|---|
> > | U | −10 + 2 = −8, not < −13 |
>
> > [!example]- Working for step 6 (process U, d(U) = −13)
> > No out-edges to relax.
>
> Longest ($d^{(6)}$ negated): P 0, Q 3, R 6 (via P), S 7 (via Q), T 10 (via Q), U 13 (via S). **Critical path P → Q → S → U, length 3 + 4 + 6 = 13.**
> **(c)** Negating creates negative edges (all of them), so Dijkstra's greedy finalisation breaks. In a general graph with cycles, longest simple path is NP-hard. It's only easy here because the graph is acyclic.

### P4. Floyd-Warshall
Vertices {1, 2, 3, 4}. Edges: 1→3 −2, 2→1 4, 2→3 3, 3→4 2, 4→2 −1.
(a) Compute D(0) to D(4) and the final Π. (b) Give the shortest paths 2→4, 4→3 and 1→2. (c) For what w(4,2) would there be a negative cycle, and how does it show up in D(4)?

> [!success]- Solution
> **(a)** For Floyd-Warshall, $D^{(k)}$ and $\Pi^{(k)}$ are full matrices. Entry (i, j) of $D^{(k)}$ is the shortest distance from i to j when only vertices 1 to k may sit in the middle of the path, so $d^{(k)}_{ij} = \min\big(d^{(k-1)}_{ij},\ d^{(k-1)}_{ik} + d^{(k-1)}_{kj}\big)$. When an entry improves, its parent becomes $\pi^{(k-1)}_{kj}$. The final Π is $\Pi^{(4)}$.
>
> **Start (k = 0): D(0) is W, Π(0) holds each edge's tail**
>
> | $D^{(0)}$ | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|
> | **1** | 0 | ∞ | −2 | ∞ |
> | **2** | 4 | 0 | 3 | ∞ |
> | **3** | ∞ | ∞ | 0 | 2 |
> | **4** | ∞ | −1 | ∞ | 0 |
>
> | $\Pi^{(0)}$ | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|
> | **1** | NIL | NIL | 1 | NIL |
> | **2** | 2 | NIL | 2 | NIL |
> | **3** | NIL | NIL | NIL | 3 |
> | **4** | NIL | 4 | NIL | NIL |
>
> **After k = 1 (vertex 1 may be in the middle of a path)**
>
> | $D^{(1)}$ | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|
> | **1** | 0 | ∞ | −2 | ∞ |
> | **2** | 4 | 0 | **2** | ∞ |
> | **3** | ∞ | ∞ | 0 | 2 |
> | **4** | ∞ | −1 | ∞ | 0 |
>
> | $\Pi^{(1)}$ | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|
> | **1** | NIL | NIL | 1 | NIL |
> | **2** | 2 | NIL | **1** | NIL |
> | **3** | NIL | NIL | NIL | 3 |
> | **4** | NIL | 4 | NIL | NIL |
>
> > [!example]- Working for k = 1 (entries that changed)
> > | Entry | Calculation | New parent |
> > |---|---|---|
> > | (2, 3) | d(2,3): d(2,1) + d(1,3) = 4 + (−2) = 2 < 3 | π(2,3) = π(1,3) = 1 |
>
> **After k = 2 (vertex 2 may be in the middle of a path)**
>
> | $D^{(2)}$ | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|
> | **1** | 0 | ∞ | −2 | ∞ |
> | **2** | 4 | 0 | 2 | ∞ |
> | **3** | ∞ | ∞ | 0 | 2 |
> | **4** | **3** | −1 | **1** | 0 |
>
> | $\Pi^{(2)}$ | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|
> | **1** | NIL | NIL | 1 | NIL |
> | **2** | 2 | NIL | 1 | NIL |
> | **3** | NIL | NIL | NIL | 3 |
> | **4** | **2** | 4 | **1** | NIL |
>
> > [!example]- Working for k = 2 (entries that changed)
> > | Entry | Calculation | New parent |
> > |---|---|---|
> > | (4, 1) | d(4,1): d(4,2) + d(2,1) = −1 + 4 = 3 < ∞ | π(4,1) = π(2,1) = 2 |
> > | (4, 3) | d(4,3): d(4,2) + d(2,3) = −1 + 2 = 1 < ∞ | π(4,3) = π(2,3) = 1 |
>
> **After k = 3 (vertex 3 may be in the middle of a path)**
>
> | $D^{(3)}$ | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|
> | **1** | 0 | ∞ | −2 | **0** |
> | **2** | 4 | 0 | 2 | **4** |
> | **3** | ∞ | ∞ | 0 | 2 |
> | **4** | 3 | −1 | 1 | 0 |
>
> | $\Pi^{(3)}$ | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|
> | **1** | NIL | NIL | 1 | **3** |
> | **2** | 2 | NIL | 1 | **3** |
> | **3** | NIL | NIL | NIL | 3 |
> | **4** | 2 | 4 | 1 | NIL |
>
> > [!example]- Working for k = 3 (entries that changed)
> > | Entry | Calculation | New parent |
> > |---|---|---|
> > | (1, 4) | d(1,4): d(1,3) + d(3,4) = −2 + 2 = 0 < ∞ | π(1,4) = π(3,4) = 3 |
> > | (2, 4) | d(2,4): d(2,3) + d(3,4) = 2 + 2 = 4 < ∞ | π(2,4) = π(3,4) = 3 |
>
> **After k = 4 (vertex 4 may be in the middle of a path)**
>
> | $D^{(4)}$ | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|
> | **1** | 0 | **−1** | −2 | 0 |
> | **2** | 4 | 0 | 2 | 4 |
> | **3** | **5** | **1** | 0 | 2 |
> | **4** | 3 | −1 | 1 | 0 |
>
> | $\Pi^{(4)}$ | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|
> | **1** | NIL | **4** | 1 | 3 |
> | **2** | 2 | NIL | 1 | 3 |
> | **3** | **2** | **4** | NIL | 3 |
> | **4** | 2 | 4 | 1 | NIL |
>
> > [!example]- Working for k = 4 (entries that changed)
> > | Entry | Calculation | New parent |
> > |---|---|---|
> > | (1, 2) | d(1,2): d(1,4) + d(4,2) = 0 + (−1) = −1 < ∞ | π(1,2) = π(4,2) = 4 |
> > | (3, 1) | d(3,1): d(3,4) + d(4,1) = 2 + 3 = 5 < ∞ | π(3,1) = π(4,1) = 2 |
> > | (3, 2) | d(3,2): d(3,4) + d(4,2) = 2 + (−1) = 1 < ∞ | π(3,2) = π(4,2) = 4 |
>
> **(b)** Read the parents from $\Pi^{(4)}$. 2→4: π24 = 3, π23 = 1, π21 = 2, so **2→1→3→4** = 4 − 2 + 2 = 4. 4→3: **4→2→1→3** = −1 + 4 − 2 = 1. 1→2: **1→3→4→2** = −2 + 2 − 1 = −1.
> **(c)** The cycles through (4,2) are 2→1→3→4→2 = 4 + w and 2→3→4→2 = 5 + w. **There's a negative cycle iff w(4,2) < −4.** It shows up as **negative diagonal entries** in D(4): with w = −5, d11 = d22 = d33 = d44 = −1, −1, −1, −2, all negative (every vertex is on or can reach a negative cycle in this case).

---

## Part B: Multiple-choice questions
Pick one option. The answer is folded below each question.

**C1.** Dijkstra with an unsorted array as the priority queue runs in
(a) O(V²) (b) O(E lg V) (c) O(V lg V + E) (d) O(VE)
> [!success]- Answer
> **(a)**: V EXTRACT-MINs at O(V) each, E DECREASE-KEYs at O(1) each. Best for dense graphs.

**C2.** How many calls to RELAX does BELLMAN-FORD make in total (not counting the final check)?
(a) V − 1 (b) E (c) (V − 1)·E (d) V·E
> [!success]- Answer
> **(c)**

**C3.** Edges: s→a 3, s→b 1, b→a 1, a→c 2, b→c 6. What is δ(s, c)?
(a) 4 (b) 5 (c) 7 (d) 8
> [!success]- Answer
> **(a)**: s→b→a→c = 1 + 1 + 2.

**C4.** For the graph in C3, Dijkstra extracts vertices in the order
(a) s, a, b, c (b) s, b, a, c (c) s, b, c, a (d) s, a, c, b
> [!success]- Answer
> **(b)**: d values when extracted: s 0, b 1, a 2, c 4.

**C5.** Bellman-Ford is correct after |V| − 1 passes because of the
(a) triangle inequality (b) upper-bound property (c) path-relaxation property (d) no-path property
> [!success]- Answer
> **(c)**

**C6.** On a graph where every edge weight equals 1, Dijkstra finalises vertices in the same distance order as
(a) DFS (b) BFS (c) Prim (d) topological sort
> [!success]- Answer
> **(b)**

**C7.** Multiplying every edge weight by a constant c > 0
(a) never changes the shortest paths (b) may change them (c) makes Dijkstra fail (d) adds c to every distance
> [!success]- Answer
> **(a)**: every path's weight is scaled by the same factor. (Compare **adding** c, which can change them.)

**C8.** Bellman-Ford **with early termination** (stop after a pass that changes nothing). Every shortest path has at most k edges. How many passes run, at most?
(a) k (b) k + 1 (c) V − 1 (d) V
> [!success]- Answer
> **(b)**: k passes to converge, plus one more pass that sees no change (and min(k+1, V−1) overall).

**C9.** During Floyd-Warshall, d_ij^(k−1) = 6, d_ik^(k−1) = 2, d_kj^(k−1) = −3. Then d_ij^(k) =
(a) 6 (b) −1 (c) 5 (d) −3
> [!success]- Answer
> **(b)**: min(6, 2 − 3).

**C10.** When Floyd-Warshall improves d_ij through k, the predecessor becomes
(a) π_ij = k (b) π_ij = π_ik (c) π_ij = π_kj (d) π_ij = i
> [!success]- Answer
> **(c)**: the last hop into j is now the last hop on the k⇝j path.

**C11.** Floyd-Warshall that keeps **every** D(k) matrix (no overwriting) uses space
(a) Θ(V) (b) Θ(V²) (c) Θ(V³) (d) Θ(V² lg V)
> [!success]- Answer
> **(c)**: n + 1 matrices of n². In place it's Θ(V²).

**C12.** In Johnson's algorithm, h(v) is computed as
(a) the out-degree of v (b) δ(s, v) from a new vertex s with 0-weight edges to every vertex, using Bellman-Ford (c) δ(s, v) using Dijkstra (d) the minimum edge weight into v
> [!success]- Answer
> **(b)**: Dijkstra can't do it, because the weights may still be negative at that point.

**C13.** After Johnson's reweighting, the weight of every path p from u to v changes by
(a) 0 (b) h(u) − h(v) (c) h(v) − h(u) (d) the number of edges × h(u)
> [!success]- Answer
> **(b)**: the h terms telescope, so all u⇝v paths shift equally and shortest paths are preserved.

**C14.** The maximum number of EXTRACT-MIN operations in one run of Dijkstra is
(a) |V| (b) |E| (c) |V| + |E| (d) |V|²
> [!success]- Answer
> **(a)**

**C15.** |V| = 6, and a shortest path from s to v has 4 edges. Bellman-Ford with any fixed edge order guarantees v.d = δ(s,v)
(a) after pass 1 (b) after at most 4 passes (c) only after pass 5 (d) only after 6 passes
> [!success]- Answer
> **(b)**

**C16.** The longest path in a **DAG** can be found in
(a) Θ(V + E) by negating the weights and running DAG-SHORTEST-PATHS (b) O(V³) only (c) exponential time only (d) O(E lg V) with Dijkstra
> [!success]- Answer
> **(a)**

**C17.** Bellman-Ford on a graph with a negative cycle that is **not** reachable from s
(a) returns FALSE (b) returns TRUE with correct distances for the reachable vertices (c) loops forever (d) returns −∞ for every vertex
> [!success]- Answer
> **(b)**

**C18.** Single-pair shortest path (one source, one destination) is known to be solvable
(a) asymptotically faster than single-source in the worst case (b) no faster, in the worst case, than the best single-source algorithms (c) only by Floyd-Warshall (d) in O(1)
> [!success]- Answer
> **(b)**: CLRS: no algorithm is known that is asymptotically faster in the worst case.

**C19.** The all-pairs "slow" matrix-multiplication method (V − 2 extensions, without repeated squaring) runs in
(a) Θ(V³) (b) Θ(V⁴) (c) Θ(V³ lg V) (d) Θ(V² lg V)
> [!success]- Answer
> **(b)**: Θ(V) extensions × Θ(V³) each. Repeated squaring gives Θ(V³ lg V).

**C20.** Which statement about Dijkstra's correctness proof is true?
(a) It needs the graph to be acyclic (b) It needs non-negative weights in the step δ(s,y) ≤ δ(s,u) (c) It needs distinct weights (d) It needs adjacency matrices
> [!success]- Answer
> **(b)**
