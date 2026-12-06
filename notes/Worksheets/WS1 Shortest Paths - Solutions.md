---
aliases: [Shortest Paths Worksheet, Worksheet 1, Practice Set Shortest Paths]
tags: [daa, worksheet, ch22, ch23]
---
# Worksheet 1 Solutions: Single-Source and All-Pairs Shortest Paths
Back to [[00 Home]] · More like this: [[Set - Shortest Paths (worksheet style)]]
Notes: [[Dijkstra's Algorithm]] · [[Bellman-Ford]] · [[DAG Shortest Paths]] · [[Floyd-Warshall]] · [[APSP via Matrix Multiplication and Johnson]]

All answers were checked by running the algorithms in code. Ties are broken alphabetically.

---

## A1. Dijkstra's algorithm
Edges: s→a 4, s→b 1, b→a 2, a→c 1, b→c 5, b→d 8, c→d 3, d→c 2

### (a) Extraction order, with d and π after each extraction
Every trace on this page uses the class matrix method from [[Bellman-Ford#The matrix method: d(k) and π(k)]]: W first, then $d^{(0)}$ and $\pi^{(0)}$, then one d row and one π row per step. For Dijkstra, step k extracts the unextracted vertex with the smallest d and relaxes its out-edges, so $d^{(k)}$ is d after the k-th extraction and the Extracted column gives the order.

**W** (row = from, column = to)

| | s | a | b | c | d |
|---|---|---|---|---|---|
| **s** | 0 | 4 | 1 | ∞ | ∞ |
| **a** | ∞ | 0 | ∞ | 1 | ∞ |
| **b** | ∞ | 2 | 0 | 5 | 8 |
| **c** | ∞ | ∞ | ∞ | 0 | 3 |
| **d** | ∞ | ∞ | ∞ | 2 | 0 |

**The d rows** (bold marks a value that changed)

| | Extracted | s | a | b | c | d |
|---|---|---|---|---|---|---|
| $d^{(0)}$ |  | 0 | ∞ | ∞ | ∞ | ∞ |
| $d^{(1)}$ | s | 0 | **4** | **1** | ∞ | ∞ |
| $d^{(2)}$ | b | 0 | **3** | 1 | **6** | **9** |
| $d^{(3)}$ | a | 0 | 3 | 1 | **4** | 9 |
| $d^{(4)}$ | c | 0 | 3 | 1 | 4 | **7** |
| $d^{(5)}$ | d | 0 | 3 | 1 | 4 | 7 |

**The π rows**

| | Extracted | s | a | b | c | d |
|---|---|---|---|---|---|---|
| $\pi^{(0)}$ |  | NIL | NIL | NIL | NIL | NIL |
| $\pi^{(1)}$ |  | NIL | s | s | NIL | NIL |
| $\pi^{(2)}$ |  | NIL | b | s | b | b |
| $\pi^{(3)}$ |  | NIL | b | s | a | b |
| $\pi^{(4)}$ |  | NIL | b | s | a | c |
| $\pi^{(5)}$ |  | NIL | b | s | a | c |

> [!example]- Working for step 1 (extract s, d(s) = 0)
> | Out-edge to | Relaxation |
> |---|---|
> | a | 0 + 4 = 4 < ∞, so d(a) = 4, π(a) = s |
> | b | 0 + 1 = 1 < ∞, so d(b) = 1, π(b) = s |

> [!example]- Working for step 2 (extract b, d(b) = 1)
> | Out-edge to | Relaxation |
> |---|---|
> | a | 1 + 2 = 3 < 4, so d(a) = 3, π(a) = b |
> | c | 1 + 5 = 6 < ∞, so d(c) = 6, π(c) = b |
> | d | 1 + 8 = 9 < ∞, so d(d) = 9, π(d) = b |

> [!example]- Working for step 3 (extract a, d(a) = 3)
> | Out-edge to | Relaxation |
> |---|---|
> | c | 3 + 1 = 4 < 6, so d(c) = 4, π(c) = a |

> [!example]- Working for step 4 (extract c, d(c) = 4)
> | Out-edge to | Relaxation |
> |---|---|
> | d | 4 + 3 = 7 < 9, so d(d) = 7, π(d) = c |

> [!example]- Working for step 5 (extract d, d(d) = 7)
> | Out-edge to | Relaxation |
> |---|---|
> | c | 7 + 2 = 9, not < 4 |

**Order: s, b, a, c, d.** Final d from $d^{(5)}$: s 0, a 3, b 1, c 4, d 7. Final π from $\pi^{(5)}$: a = b, b = s, c = a, d = c.

### (b) Shortest-paths tree
```
s ──1──▶ b ──2──▶ a ──1──▶ c ──3──▶ d
```
(The tree edges are (s,b), (b,a), (a,c) and (c,d). Here the tree happens to be a single path.)

### (c) Counterexample: at most 4 vertices, one negative edge, no negative cycle
Edges: s→a 2, s→b 4, **b→a −3**, a→c 1. (There are no cycles at all, so no negative cycle.)

The same Dijkstra trace on this graph:

**W** (row = from, column = to)

| | s | a | b | c |
|---|---|---|---|---|
| **s** | 0 | 2 | 4 | ∞ |
| **a** | ∞ | 0 | ∞ | 1 |
| **b** | ∞ | −3 | 0 | ∞ |
| **c** | ∞ | ∞ | ∞ | 0 |

**The d rows** (bold marks a value that changed)

| | Extracted | s | a | b | c |
|---|---|---|---|---|---|
| $d^{(0)}$ |  | 0 | ∞ | ∞ | ∞ |
| $d^{(1)}$ | s | 0 | **2** | **4** | ∞ |
| $d^{(2)}$ | a | 0 | 2 | 4 | **3** |
| $d^{(3)}$ | c | 0 | 2 | 4 | 3 |
| $d^{(4)}$ | b | 0 | **1** | 4 | 3 |

**The π rows**

| | Extracted | s | a | b | c |
|---|---|---|---|---|---|
| $\pi^{(0)}$ |  | NIL | NIL | NIL | NIL |
| $\pi^{(1)}$ |  | NIL | s | s | NIL |
| $\pi^{(2)}$ |  | NIL | s | s | a |
| $\pi^{(3)}$ |  | NIL | s | s | a |
| $\pi^{(4)}$ |  | NIL | b | s | a |

> [!example]- Working for step 1 (extract s, d(s) = 0)
> | Out-edge to | Relaxation |
> |---|---|
> | a | 0 + 2 = 2 < ∞, so d(a) = 2, π(a) = s |
> | b | 0 + 4 = 4 < ∞, so d(b) = 4, π(b) = s |

> [!example]- Working for step 2 (extract a, d(a) = 2)
> | Out-edge to | Relaxation |
> |---|---|
> | c | 2 + 1 = 3 < ∞, so d(c) = 3, π(c) = a |

> [!example]- Working for step 3 (extract c, d(c) = 3)
> No out-edges to relax.

> [!example]- Working for step 4 (extract b, d(b) = 4)
> | Out-edge to | Relaxation |
> |---|---|
> | a | 4 + (−3) = 1 < 2, so d(a) = 1, π(a) = b |

Step 2 extracts a, so a counts as final and (a,c) is relaxed with a.d = 2. Step 4 extracts b, and RELAX(b,a) lowers a.d to 1, but (a,c) is never relaxed again.

**Dijkstra outputs c.d = 3, but δ(s,c) = 4 − 3 + 1 = 2.** It's wrong because the vertex a was finalised before the shorter route through the negative edge was seen.

> [!tip] Why you need 4 vertices
> With only s, a, b, the final RELAX(b,a) fixes a.d itself, so every output is still correct. The error only shows up in a vertex (c) that hangs **after** the prematurely finalised vertex.

---

## A2. Bellman-Ford
Edge order: (s,a,6), (s,b,7), (a,c,5), (a,d,−4), (a,b,8), (b,c,−3), (b,d,9), (c,a,−2), (d,s,2), (d,c,7)

### (a) d after each pass
For Bellman-Ford, step k is one round. Each entry $d^{(k)}(v)$ is the smallest of $d^{(k-1)}(v)$ and $d^{(k-1)}(u) + w(u,v)$ over the edges in column v of W, so it is the shortest distance from s using at most k edges. |V| = 5, so the rows run to $d^{(4)}$, and the last callout is the check row $d^{(5)}$.

The matrix method computes each row from the previous row only, so the edge order above doesn't change the rows, and the final answer is the same as the pass-by-pass method gives.

**W** (row = from, column = to)

| | s | a | b | c | d |
|---|---|---|---|---|---|
| **s** | 0 | 6 | 7 | ∞ | ∞ |
| **a** | ∞ | 0 | 8 | 5 | −4 |
| **b** | ∞ | ∞ | 0 | −3 | 9 |
| **c** | ∞ | −2 | ∞ | 0 | ∞ |
| **d** | 2 | ∞ | ∞ | 7 | 0 |

**The d rows** (bold marks a value that changed)

| | s | a | b | c | d |
|---|---|---|---|---|---|
| $d^{(0)}$ | 0 | ∞ | ∞ | ∞ | ∞ |
| $d^{(1)}$ | 0 | **6** | **7** | ∞ | ∞ |
| $d^{(2)}$ | 0 | 6 | 7 | **4** | **2** |
| $d^{(3)}$ | 0 | **2** | 7 | 4 | 2 |
| $d^{(4)}$ | 0 | 2 | 7 | 4 | **−2** |

**The π rows**

| | s | a | b | c | d |
|---|---|---|---|---|---|
| $\pi^{(0)}$ | NIL | NIL | NIL | NIL | NIL |
| $\pi^{(1)}$ | NIL | s | s | NIL | NIL |
| $\pi^{(2)}$ | NIL | s | s | b | a |
| $\pi^{(3)}$ | NIL | c | s | b | a |
| $\pi^{(4)}$ | NIL | c | s | b | a |

> [!example]- Working for k = 1 (from d(0) = 0, ∞, ∞, ∞, ∞)
> | v | Column v of W, plus the previous row | $d^{(1)}(v)$ | $\pi^{(1)}(v)$ |
> |---|---|---|---|
> | s | old 0; from d: ∞ + 2 = ∞ | 0 | NIL |
> | a | old ∞; from s: 0 + 6 = 6; from c: ∞ + (−2) = ∞ | **6** | s |
> | b | old ∞; from s: 0 + 7 = 7; from a: ∞ + 8 = ∞ | **7** | s |
> | c | old ∞; from a, b, d: all ∞ | ∞ | NIL |
> | d | old ∞; from a, b: both ∞ | ∞ | NIL |

> [!example]- Working for k = 2 (from d(1) = 0, 6, 7, ∞, ∞)
> | v | Column v of W, plus the previous row | $d^{(2)}(v)$ | $\pi^{(2)}(v)$ |
> |---|---|---|---|
> | s | old 0; from d: ∞ + 2 = ∞ | 0 | NIL |
> | a | old 6; from s: 0 + 6 = 6; from c: ∞ + (−2) = ∞ | 6 | s |
> | b | old 7; from s: 0 + 7 = 7; from a: 6 + 8 = 14 | 7 | s |
> | c | old ∞; from a: 6 + 5 = 11; from b: 7 + (−3) = 4; from d: ∞ + 7 = ∞ | **4** | b |
> | d | old ∞; from a: 6 + (−4) = 2; from b: 7 + 9 = 16 | **2** | a |

> [!example]- Working for k = 3 (from d(2) = 0, 6, 7, 4, 2)
> | v | Column v of W, plus the previous row | $d^{(3)}(v)$ | $\pi^{(3)}(v)$ |
> |---|---|---|---|
> | s | old 0; from d: 2 + 2 = 4 | 0 | NIL |
> | a | old 6; from s: 0 + 6 = 6; from c: 4 + (−2) = 2 | **2** | c |
> | b | old 7; from s: 0 + 7 = 7; from a: 6 + 8 = 14 | 7 | s |
> | c | old 4; from a: 6 + 5 = 11; from b: 7 + (−3) = 4; from d: 2 + 7 = 9 | 4 | b |
> | d | old 2; from a: 6 + (−4) = 2; from b: 7 + 9 = 16 | 2 | a |

> [!example]- Working for k = 4 (from d(3) = 0, 2, 7, 4, 2)
> | v | Column v of W, plus the previous row | $d^{(4)}(v)$ | $\pi^{(4)}(v)$ |
> |---|---|---|---|
> | s | old 0; from d: 2 + 2 = 4 | 0 | NIL |
> | a | old 2; from s: 0 + 6 = 6; from c: 4 + (−2) = 2 | 2 | c |
> | b | old 7; from s: 0 + 7 = 7; from a: 2 + 8 = 10 | 7 | s |
> | c | old 4; from a: 2 + 5 = 7; from b: 7 + (−3) = 4; from d: 2 + 7 = 9 | 4 | b |
> | d | old 2; from a: 2 + (−4) = −2; from b: 7 + 9 = 16 | **−2** | a |

> [!example]- Check row k = 5 (from d(4) = 0, 2, 7, 4, −2)
> | v | Column v of W, plus the previous row | $d^{(5)}(v)$ |
> |---|---|---|
> | s | old 0; from d: −2 + 2 = 0 | 0 |
> | a | old 2; from s: 0 + 6 = 6; from c: 4 + (−2) = 2 | 2 |
> | b | old 7; from s: 0 + 7 = 7; from a: 2 + 8 = 10 | 7 |
> | c | old 4; from a: 2 + 5 = 7; from b: 7 + (−3) = 4; from d: −2 + 7 = 5 | 4 |
> | d | old −2; from a: 2 + (−4) = −2; from b: 7 + 9 = 16 | −2 |
>
> $d^{(5)} = d^{(4)}$, so no negative cycle is reachable from s. The answer is TRUE.

**The values stop changing after row 4.** Row 4 is the last row that changed (d drops to −2), and the check row $d^{(5)}$ is the first with no change. The pass-by-pass method with the given edge order settles sooner, after pass 2, because one pass can reuse a value it lowered earlier in the same pass. The matrix method never does that, so d needs one row per edge of s→b→c→a→d.
Final d from $d^{(4)}$: s 0, a 2, b 7, c 4, d −2. π from $\pi^{(4)}$: a = c, b = s, c = b, d = a. Shortest path to d: s→b→c→a→d = 7 − 3 − 2 − 4 = −2.

### (b) TRUE or FALSE?
Compare the check row $d^{(5)}$ (the last callout above) with $d^{(4)}$. They are equal in every column, so no edge can still lower an estimate, and **it returns TRUE**. No negative-weight cycle is reachable from s.
The closest call is column s. The entry from d is −2 + 2 = 0, which ties the old value 0 but does not drop below it.

### (c) For what w(d,s) is there a negative cycle?
Any cycle through edge (d,s) is (a path s⇝d) + (d,s). The lightest s⇝d path that doesn't use (d,s) has weight δ(s,d) = −2, via s→b→c→a→d.
So the cycle **s → b → c → a → d → s** weighs 7 − 3 − 2 − 4 + w(d,s) = **w(d,s) − 2**.

**There's a negative cycle iff w(d,s) < 2.** At the given w(d,s) = 2 this cycle weighs exactly **0**, which is why column s of the check row tied at 0 but did not drop.
(The other cycles don't matter: a→b→c→a = 8 − 3 − 2 = 3 and c→a→d→c = −2 − 4 + 7 = 1 are both positive whatever w(d,s) is.)

---

## A3. Shortest and longest paths in a DAG
Edges: A→B 5, A→C 3, B→C 2, B→D 6, C→D 7, C→E 4, C→F 2, D→E −1, D→F 1, E→F −2

### (a) Topological order and DAG-SHORTEST-PATHS from A
**Topological order: A, B, C, D, E, F.** (Every edge goes left to right.)

For DAG-SHORTEST-PATHS, step k processes the k-th vertex of the topological order and relaxes its out-edges, so $d^{(k)}$ is d after that vertex is done. The Vertex column names it.

Topological order: A, B, C, D, E, F

**W** (row = from, column = to)

| | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| **A** | 0 | 5 | 3 | ∞ | ∞ | ∞ |
| **B** | ∞ | 0 | 2 | 6 | ∞ | ∞ |
| **C** | ∞ | ∞ | 0 | 7 | 4 | 2 |
| **D** | ∞ | ∞ | ∞ | 0 | −1 | 1 |
| **E** | ∞ | ∞ | ∞ | ∞ | 0 | −2 |
| **F** | ∞ | ∞ | ∞ | ∞ | ∞ | 0 |

**The d rows** (bold marks a value that changed)

| | Vertex | A | B | C | D | E | F |
|---|---|---|---|---|---|---|---|
| $d^{(0)}$ |  | 0 | ∞ | ∞ | ∞ | ∞ | ∞ |
| $d^{(1)}$ | A | 0 | **5** | **3** | ∞ | ∞ | ∞ |
| $d^{(2)}$ | B | 0 | 5 | 3 | **11** | ∞ | ∞ |
| $d^{(3)}$ | C | 0 | 5 | 3 | **10** | **7** | **5** |
| $d^{(4)}$ | D | 0 | 5 | 3 | 10 | 7 | 5 |
| $d^{(5)}$ | E | 0 | 5 | 3 | 10 | 7 | 5 |
| $d^{(6)}$ | F | 0 | 5 | 3 | 10 | 7 | 5 |

**The π rows**

| | Vertex | A | B | C | D | E | F |
|---|---|---|---|---|---|---|---|
| $\pi^{(0)}$ |  | NIL | NIL | NIL | NIL | NIL | NIL |
| $\pi^{(1)}$ |  | NIL | A | A | NIL | NIL | NIL |
| $\pi^{(2)}$ |  | NIL | A | A | B | NIL | NIL |
| $\pi^{(3)}$ |  | NIL | A | A | C | C | C |
| $\pi^{(4)}$ |  | NIL | A | A | C | C | C |
| $\pi^{(5)}$ |  | NIL | A | A | C | C | C |
| $\pi^{(6)}$ |  | NIL | A | A | C | C | C |

> [!example]- Working for step 1 (process A, d(A) = 0)
> | Out-edge to | Relaxation |
> |---|---|
> | B | 0 + 5 = 5 < ∞, so d(B) = 5, π(B) = A |
> | C | 0 + 3 = 3 < ∞, so d(C) = 3, π(C) = A |

> [!example]- Working for step 2 (process B, d(B) = 5)
> | Out-edge to | Relaxation |
> |---|---|
> | C | 5 + 2 = 7, not < 3 |
> | D | 5 + 6 = 11 < ∞, so d(D) = 11, π(D) = B |

> [!example]- Working for step 3 (process C, d(C) = 3)
> | Out-edge to | Relaxation |
> |---|---|
> | D | 3 + 7 = 10 < 11, so d(D) = 10, π(D) = C |
> | E | 3 + 4 = 7 < ∞, so d(E) = 7, π(E) = C |
> | F | 3 + 2 = 5 < ∞, so d(F) = 5, π(F) = C |

> [!example]- Working for step 4 (process D, d(D) = 10)
> | Out-edge to | Relaxation |
> |---|---|
> | E | 10 + (−1) = 9, not < 7 |
> | F | 10 + 1 = 11, not < 5 |

> [!example]- Working for step 5 (process E, d(E) = 7)
> | Out-edge to | Relaxation |
> |---|---|
> | F | 7 + (−2) = 5, not < 5 |

> [!example]- Working for step 6 (process F, d(F) = 5)
> No out-edges to relax.

Final d from $d^{(6)}$: A 0, B 5, C 3, D 10, E 7, F 5. Final π from $\pi^{(6)}$: B = A, C = A, D = C, E = C, F = C.

(F has two shortest paths of weight 5: A→C→F and A→C→E→F. RELAX only updates on a strict `>`, so π(F) = C. Step 5 shows it: 7 + (−2) = 5 is not < 5.)

### (b) Longest (critical) path A→F
**Change:** initialise d = **−∞** (s.d = 0) and flip RELAX to `if v.d < u.d + w(u,v)`. Equivalently, **negate every weight** and run DAG-SHORTEST-PATHS. This only works because the graph is acyclic. Longest simple path is NP-hard in general graphs.

The trace below is DAG-SHORTEST-PATHS on the negated weights, so W holds −w(u,v). Negate every value in a d row to read it as a longest distance. The π rows need no change.

Topological order: A, B, C, D, E, F

**W** (row = from, column = to)

| | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| **A** | 0 | −5 | −3 | ∞ | ∞ | ∞ |
| **B** | ∞ | 0 | −2 | −6 | ∞ | ∞ |
| **C** | ∞ | ∞ | 0 | −7 | −4 | −2 |
| **D** | ∞ | ∞ | ∞ | 0 | 1 | −1 |
| **E** | ∞ | ∞ | ∞ | ∞ | 0 | 2 |
| **F** | ∞ | ∞ | ∞ | ∞ | ∞ | 0 |

**The d rows** (bold marks a value that changed)

| | Vertex | A | B | C | D | E | F |
|---|---|---|---|---|---|---|---|
| $d^{(0)}$ |  | 0 | ∞ | ∞ | ∞ | ∞ | ∞ |
| $d^{(1)}$ | A | 0 | **−5** | **−3** | ∞ | ∞ | ∞ |
| $d^{(2)}$ | B | 0 | −5 | **−7** | **−11** | ∞ | ∞ |
| $d^{(3)}$ | C | 0 | −5 | −7 | **−14** | **−11** | **−9** |
| $d^{(4)}$ | D | 0 | −5 | −7 | −14 | **−13** | **−15** |
| $d^{(5)}$ | E | 0 | −5 | −7 | −14 | −13 | −15 |
| $d^{(6)}$ | F | 0 | −5 | −7 | −14 | −13 | −15 |

**The π rows**

| | Vertex | A | B | C | D | E | F |
|---|---|---|---|---|---|---|---|
| $\pi^{(0)}$ |  | NIL | NIL | NIL | NIL | NIL | NIL |
| $\pi^{(1)}$ |  | NIL | A | A | NIL | NIL | NIL |
| $\pi^{(2)}$ |  | NIL | A | B | B | NIL | NIL |
| $\pi^{(3)}$ |  | NIL | A | B | C | C | C |
| $\pi^{(4)}$ |  | NIL | A | B | C | D | D |
| $\pi^{(5)}$ |  | NIL | A | B | C | D | D |
| $\pi^{(6)}$ |  | NIL | A | B | C | D | D |

> [!example]- Working for step 1 (process A, d(A) = 0)
> | Out-edge to | Relaxation |
> |---|---|
> | B | 0 + (−5) = −5 < ∞, so d(B) = −5, π(B) = A |
> | C | 0 + (−3) = −3 < ∞, so d(C) = −3, π(C) = A |

> [!example]- Working for step 2 (process B, d(B) = −5)
> | Out-edge to | Relaxation |
> |---|---|
> | C | −5 + (−2) = −7 < −3, so d(C) = −7, π(C) = B |
> | D | −5 + (−6) = −11 < ∞, so d(D) = −11, π(D) = B |

> [!example]- Working for step 3 (process C, d(C) = −7)
> | Out-edge to | Relaxation |
> |---|---|
> | D | −7 + (−7) = −14 < −11, so d(D) = −14, π(D) = C |
> | E | −7 + (−4) = −11 < ∞, so d(E) = −11, π(E) = C |
> | F | −7 + (−2) = −9 < ∞, so d(F) = −9, π(F) = C |

> [!example]- Working for step 4 (process D, d(D) = −14)
> | Out-edge to | Relaxation |
> |---|---|
> | E | −14 + 1 = −13 < −11, so d(E) = −13, π(E) = D |
> | F | −14 + (−1) = −15 < −9, so d(F) = −15, π(F) = D |

> [!example]- Working for step 5 (process E, d(E) = −13)
> | Out-edge to | Relaxation |
> |---|---|
> | F | −13 + 2 = −11, not < −15 |

> [!example]- Working for step 6 (process F, d(F) = −15)
> No out-edges to relax.

**Critical path: A → B → C → D → F, length 5 + 2 + 7 + 1 = 15.** Follow $\pi^{(6)}$ back from F: F ← D ← C ← B ← A.
Longest-path d ($d^{(6)}$ negated): A 0, B 5, C 7, D 14, E 13, F 15.

### (c) Why negative edges are fine, and the running time
Vertices are processed in topological order, so when u's out-edges are relaxed, **every edge into u has already been relaxed** and u.d is final. Each shortest path's edges therefore get relaxed in path order (the path-relaxation property), whatever their signs. Dijkstra picks vertices by d value instead, and a negative edge can lower the d of an already-finalised vertex.
**Running time Θ(V + E):** topological sort Θ(V + E), and each edge is relaxed once.

---

## A4. Floyd-Warshall
Edges: 1→2 3, 1→4 7, 2→1 8, 2→3 2, 3→1 5, 3→4 1, 4→1 2

### (a) All matrices
For Floyd-Warshall, $D^{(k)}$ and $\Pi^{(k)}$ are full matrices. Entry (i, j) of $D^{(k)}$ is the shortest distance from i to j when only vertices 1 to k may sit in the middle of the path, so $d^{(k)}_{ij} = \min\big(d^{(k-1)}_{ij},\ d^{(k-1)}_{ik} + d^{(k-1)}_{kj}\big)$. When an entry improves, its parent becomes $\pi^{(k-1)}_{kj}$.

**Start (k = 0): D(0) is W, Π(0) holds each edge's tail**

| $D^{(0)}$ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| **1** | 0 | 3 | ∞ | 7 |
| **2** | 8 | 0 | 2 | ∞ |
| **3** | 5 | ∞ | 0 | 1 |
| **4** | 2 | ∞ | ∞ | 0 |

| $\Pi^{(0)}$ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| **1** | NIL | 1 | NIL | 1 |
| **2** | 2 | NIL | 2 | NIL |
| **3** | 3 | NIL | NIL | 3 |
| **4** | 4 | NIL | NIL | NIL |

**After k = 1 (vertex 1 may be in the middle of a path)**

| $D^{(1)}$ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| **1** | 0 | 3 | ∞ | 7 |
| **2** | 8 | 0 | 2 | **15** |
| **3** | 5 | **8** | 0 | 1 |
| **4** | 2 | **5** | ∞ | 0 |

| $\Pi^{(1)}$ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| **1** | NIL | 1 | NIL | 1 |
| **2** | 2 | NIL | 2 | **1** |
| **3** | 3 | **1** | NIL | 3 |
| **4** | 4 | **1** | NIL | NIL |

> [!example]- Working for k = 1 (entries that changed)
> | Entry | Calculation | New parent |
> |---|---|---|
> | (2, 4) | d(2,4): d(2,1) + d(1,4) = 8 + 7 = 15 < ∞ | π(2,4) = π(1,4) = 1 |
> | (3, 2) | d(3,2): d(3,1) + d(1,2) = 5 + 3 = 8 < ∞ | π(3,2) = π(1,2) = 1 |
> | (4, 2) | d(4,2): d(4,1) + d(1,2) = 2 + 3 = 5 < ∞ | π(4,2) = π(1,2) = 1 |

**After k = 2 (vertex 2 may be in the middle of a path)**

| $D^{(2)}$ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| **1** | 0 | 3 | **5** | 7 |
| **2** | 8 | 0 | 2 | 15 |
| **3** | 5 | 8 | 0 | 1 |
| **4** | 2 | 5 | **7** | 0 |

| $\Pi^{(2)}$ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| **1** | NIL | 1 | **2** | 1 |
| **2** | 2 | NIL | 2 | 1 |
| **3** | 3 | 1 | NIL | 3 |
| **4** | 4 | 1 | **2** | NIL |

> [!example]- Working for k = 2 (entries that changed)
> | Entry | Calculation | New parent |
> |---|---|---|
> | (1, 3) | d(1,3): d(1,2) + d(2,3) = 3 + 2 = 5 < ∞ | π(1,3) = π(2,3) = 2 |
> | (4, 3) | d(4,3): d(4,2) + d(2,3) = 5 + 2 = 7 < ∞ | π(4,3) = π(2,3) = 2 |

**After k = 3 (vertex 3 may be in the middle of a path)**

| $D^{(3)}$ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| **1** | 0 | 3 | 5 | **6** |
| **2** | **7** | 0 | 2 | **3** |
| **3** | 5 | 8 | 0 | 1 |
| **4** | 2 | 5 | 7 | 0 |

| $\Pi^{(3)}$ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| **1** | NIL | 1 | 2 | **3** |
| **2** | **3** | NIL | 2 | **3** |
| **3** | 3 | 1 | NIL | 3 |
| **4** | 4 | 1 | 2 | NIL |

> [!example]- Working for k = 3 (entries that changed)
> | Entry | Calculation | New parent |
> |---|---|---|
> | (1, 4) | d(1,4): d(1,3) + d(3,4) = 5 + 1 = 6 < 7 | π(1,4) = π(3,4) = 3 |
> | (2, 1) | d(2,1): d(2,3) + d(3,1) = 2 + 5 = 7 < 8 | π(2,1) = π(3,1) = 3 |
> | (2, 4) | d(2,4): d(2,3) + d(3,4) = 2 + 1 = 3 < 15 | π(2,4) = π(3,4) = 3 |

**After k = 4 (vertex 4 may be in the middle of a path)**

| $D^{(4)}$ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| **1** | 0 | 3 | 5 | 6 |
| **2** | **5** | 0 | 2 | 3 |
| **3** | **3** | **6** | 0 | 1 |
| **4** | 2 | 5 | 7 | 0 |

| $\Pi^{(4)}$ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| **1** | NIL | 1 | 2 | 3 |
| **2** | **4** | NIL | 2 | 3 |
| **3** | **4** | 1 | NIL | 3 |
| **4** | 4 | 1 | 2 | NIL |

> [!example]- Working for k = 4 (entries that changed)
> | Entry | Calculation | New parent |
> |---|---|---|
> | (2, 1) | d(2,1): d(2,4) + d(4,1) = 3 + 2 = 5 < 7 | π(2,1) = π(4,1) = 4 |
> | (3, 1) | d(3,1): d(3,4) + d(4,1) = 1 + 2 = 3 < 5 | π(3,1) = π(4,1) = 4 |
> | (3, 2) | d(3,2): d(3,4) + d(4,2) = 1 + 5 = 6 < 8 | π(3,2) = π(4,2) = 1 |

### (b) Actual paths (follow Π backwards from j)
Read the parents from $\Pi^{(4)}$.
- **4 → 3:** π43 = 2, π42 = 1, π41 = 4, so the path is **4 → 1 → 2 → 3**, weight 2 + 3 + 2 = **7** ✓
- **2 → 1:** π21 = 4, π24 = 3, π23 = 2, so the path is **2 → 3 → 4 → 1**, weight 2 + 1 + 2 = **5** ✓

### (c) Detecting a negative cycle
Look at the **diagonal of D(n)**. There's a negative-weight cycle iff some **d_ii < 0** (the cycle through i is shorter than staying put). Here every d_ii = 0, so there is none.

---

## Part B: MCQs
| Q | Ans | Why |
|---|---|---|
| B1 | **(c) Θ(VE)** | V−1 passes × E relaxations. (CLRS 4e words it as O(V² + VE) because scanning the adjacency lists also visits the V list heads. That's Θ(VE) whenever E = Ω(V).) |
| B2 | **(b) O((V+E) lg V)** | V EXTRACT-MINs + ≤ E DECREASE-KEYs, each O(lg V) |
| B3 | **(a) O(V lg V + E)** | DECREASE-KEY is O(1) amortised |
| B4 | **(d) Θ(V+E)** | topological sort + one pass over the edges |
| B5 | **(b) Θ(V³) time and Θ(V²) space** | dropping the superscripts is safe (CLRS ex. 23.2-4) |
| B6 | **(b) O(V² lg V + VE)** | one Bellman-Ford O(VE), then V Dijkstras × O(V lg V + E) |
| B7 | **(c) Θ(V³ lg V)** | ⌈lg(V−1)⌉ squarings × Θ(V³) each |
| B8 | **(d) Dijkstra** | the others handle negative edges correctly |
| B9 | **(c)** a negative cycle **reachable from s** | an unreachable cycle keeps d = ∞, so it's never detected |
| B10 | **(b)** some d_ii < 0 | |
| B11 | **(a)** ŵ(u,v) = w(u,v) + h(u) − h(v) | with h(v) = δ(s, v) from the added vertex s |
| B12 | **(b)** paths with more edges gain more weight | e.g. 1+1 vs 3 becomes 3+3 vs 5 with c = 2 |
| B13 | **(c) 5** | s→a→b→c = 2 + 1 + 2. (s→a→c = 8 and s→b→c = 7.) |
| B14 | **(b) after at most 3 passes** | path-relaxation: pass i fixes the i-th edge of the path, whatever the edge order |
| B15 | **(c)** min(d_ij^(k−1), d_ik^(k−1) + d_kj^(k−1)) | |
| B16 | **(d)** t_ij^(k−1) ∨ (t_ik^(k−1) ∧ t_kj^(k−1)) | |
| B17 | **(b)** always report a negative-weight cycle | the negative edge {u,v} becomes u→v and v→u, a 2-cycle of weight 2w < 0 |
| B18 | (missing on the sheet) | |
| B19 | **(a) 7** | min(9, 4 + 3) |
| B20 | **(b) \|E\|** | each edge is relaxed once and causes at most one DECREASE-KEY |
