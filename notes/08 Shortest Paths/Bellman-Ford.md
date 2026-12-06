---
aliases: [Bellman Ford, BELLMAN-FORD, Bellman-Ford Algorithm, CLRS 22.1]
tags: [daa, ch22, high-yield]
---
# The Bellman-Ford Algorithm (CLRS 22.1)
Back to [[00 Home]] · Basics: [[Shortest Paths and Relaxation]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Find the shortest distance from a source vertex s to every other vertex when some edge weights may be negative. Also report whether a negative-weight cycle can be reached from s. If one can, going around it again and again keeps lowering the weight, so some shortest paths do not exist.
>
> **Idea.** Build the answer one edge at a time. Row $d^{(k)}$ holds the shortest distance from s to every vertex using **at most k edges**. You get row k from row k − 1: a best path of at most k edges either is a best path of at most k − 1 edges, or is one of those followed by one more edge into v. A shortest path never needs more than $|V|-1$ edges, so row $d^{(|V|-1)}$ is the answer. Then compute one more row. If anything still drops, a negative cycle must be the cause.

## How it works, step by step
1. Write the weight matrix W. Row u, column v holds w(u,v). Put 0 on the diagonal and ∞ where there is no edge.
2. Write $d^{(0)}$: 0 for s, ∞ for every other vertex. Write $\pi^{(0)}$: NIL everywhere.
3. For k = 1, 2, …, |V| − 1, compute $d^{(k)}$ and $\pi^{(k)}$ from row k − 1 only. For each vertex v, go down column v of W. Add each finite entry w(u,v) to $d^{(k-1)}(u)$, and take the smallest of these sums and the old value $d^{(k-1)}(v)$. That is $d^{(k)}(v)$. The u that gave it is $\pi^{(k)}(v)$. If nothing beats the old value, keep the old parent.
4. Compute one more row, $d^{(|V|)}$, the same way. If any entry is smaller than in $d^{(|V|-1)}$, return FALSE. A negative-weight cycle can be reached from s.
5. Otherwise, return TRUE. $d^{(|V|-1)}$ holds the true distances, and $\pi^{(|V|-1)}$ gives the shortest paths.

## Pseudocode
Single-source shortest paths that **allows negative edge weights** and **detects negative-weight cycles** reachable from s. It returns FALSE if one exists. n = |V|.

```
BELLMAN-FORD(W, s)
  for each vertex v:  d(0)[v] = ∞;  π(0)[v] = NIL
  d(0)[s] = 0
  for k = 1 to n
      for each vertex v
          d(k)[v] = d(k-1)[v];  π(k)[v] = π(k-1)[v]       // keep the old value
          for each vertex u ≠ v with W[u][v] ≠ ∞         // column v of W
              if d(k-1)[u] + W[u][v] < d(k)[v]
                  d(k)[v] = d(k-1)[u] + W[u][v]
                  π(k)[v] = u
  for each vertex v
      if d(n)[v] < d(n-1)[v]
          return FALSE            // negative-weight cycle reachable from s
  return TRUE                     // answer: d(n-1) and π(n-1)
```

**Reading the pseudocode**
- `d(k)[v]` is $d^{(k)}(v)$, the shortest distance from s to v using at most k edges. `π(k)[v]` is the vertex just before v on that path.
- The loop runs k = 1 to n. Rows 1 to n − 1 build the answer. Row n is only the check.
- Each row is filled from the row above it. A value computed in row k is never used while row k is still being filled.
- The inner loop reads column v of W, which lists every edge that enters v.
- The test uses strict <, so a tie keeps the old value and the old parent.
- `return FALSE` means a negative-weight cycle is reachable from s. `return TRUE` means $d^{(n-1)}(v) = \delta(s,v)$, the true shortest distance, for every v.

## The matrix method: d(k) and π(k)
**What each piece is**
- **W** is the weight matrix. The entry in row u, column v is w(u,v). It is 0 on the diagonal and ∞ where there is no edge. Column v lists every edge that **enters** v. That is the column you read when you update v.
- **$d^{(k)}$** is one row with one entry per vertex. $d^{(k)}(v)$ is the shortest distance from s to v using at most k edges.
- **$\pi^{(k)}$** is one row with one entry per vertex. $\pi^{(k)}(v)$ is the vertex just before v on that best path.
- **$d^{(0)}$** is 0 for s and ∞ for every other vertex. **$\pi^{(0)}$** is NIL everywhere.

**The rule for going from k − 1 to k**

$$d^{(k)}(v) = \min_{u}\big\{d^{(k-1)}(u) + w(u,v)\big\}$$

- The min runs over every vertex u, including v itself. W has 0 on the diagonal, so the u = v term is $d^{(k-1)}(v)$. That is how "keep the old value" comes in.
- $\pi^{(k)}(v)$ is the u that gives the minimum. If nothing is strictly smaller than the old value $d^{(k-1)}(v)$, keep the old parent: $\pi^{(k)}(v) = \pi^{(k-1)}(v)$.
- Every entry of row k uses only row k − 1. Don't use a value from row k while you are still filling row k.

**How to fill one entry by hand.** To get $d^{(k)}(v)$, go down column v of W. For each finite entry w(u,v), add $d^{(k-1)}(u)$ from the previous row. Write the smallest of these sums and the old value $d^{(k-1)}(v)$. Write the u that gave it as $\pi^{(k)}(v)$.

**How many rows.** Compute up to $k = |V|-1$. To check for a negative cycle, compute one more row, $d^{(|V|)}$. If any entry is smaller than in $d^{(|V|-1)}$, a negative cycle is reachable from s and the answer is FALSE. If the row is unchanged, the answer is TRUE. If two consecutive rows are equal at any point, every later row is the same too, so you can stop there.

### Worked example (the worksheet A2 graph, source s)
Edges: s→a 6, s→b 7, a→c 5, a→d −4, a→b 8, b→c −3, b→d 9, c→a −2, d→s 2, d→c 7. |V| = 5, so you compute $d^{(1)}$ to $d^{(4)}$, then $d^{(5)}$ as the check.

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
> | d | old 2; from a: 6 + (−4) = 2; from b: 7 + 9 = 16 | 2 | a (a tie, so keep the old parent) |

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

**Reading the answer.** The final distances are $d^{(4)}$: s 0, a 2, b 7, c 4, d −2. To get the path to d, follow $\pi^{(4)}$ backwards: d ← a ← c ← b ← s. So the path is s→b→c→a→d, with weight 7 − 3 − 2 − 4 = −2.

> [!warning] Don't mix this up with Floyd-Warshall
> [[Floyd-Warshall]] also writes $D^{(0)}, \Pi^{(0)}, D^{(1)}, \Pi^{(1)}, \dots$, but there each one is a full $|V|\times|V|$ matrix, one entry for every pair of vertices. There, k means "only vertices 1 to k may appear in the middle of a path". In the Bellman-Ford matrix method, $d^{(k)}$ and $\pi^{(k)}$ are single rows for the one source s, and k means "at most k edges".

## Why |V| − 1 rows? (Lemma 22.2)
Assume no negative cycle is reachable from s. Row k is exact for every vertex that has a shortest path with at most k edges. Every reachable vertex has a shortest path that never repeats a vertex, and such a path has at most |V| − 1 edges. So row |V| − 1 is exact for every vertex.

## Number of rows: every fact you need
| Question | Answer |
|---|---|
| How many rows do you compute? | $d^{(0)}$ to $d^{(\|V\|-1)}$, which is $\|V\|-1$ rounds after the starting row. A graph with 5 vertices needs $d^{(1)}$ to $d^{(4)}$. |
| Is there anything after that? | One more row, $d^{(\|V\|)}$, as the negative-cycle check. It is not part of the answer. |
| Why $\|V\|-1$? | Some shortest path never repeats a vertex, so it has at most $\|V\|-1$ edges, and row k covers every path of at most k edges. |
| When is one vertex v correct? | From row k on, where k is the fewest edges on any shortest path from s to v. In the worked example, d first reaches −2 in row 4, because its shortest path s→b→c→a→d has 4 edges. |
| "In which round do the values stop changing?" | The last k where $d^{(k)}$ differs from $d^{(k-1)}$. In the worked example the last change is in row 4, where d drops to −2. Row 5 is the first with no change. |
| Can you stop early? | Yes. If $d^{(k)} = d^{(k-1)}$, every later row is the same. Row k + 1 is computed from row k exactly as row k was from row k − 1, so nothing new can appear. |
| What happens with a reachable negative cycle? | The rows never settle. Row $\|V\|$ is smaller than row $\|V\|-1$ somewhere, so the answer is FALSE. |
| Which row do $\pi$ values come from? | The last row, $\pi^{(\|V\|-1)}$. Follow it backwards from v to s to read off the path. |

## Why the check works (Theorem 22.4)
> [!tip] The proof in plain words
> Write d for the row $d^{(|V|-1)}$. The check row $d^{(|V|)}$ is smaller than d somewhere exactly when some edge (u,v) still has $d(u) + w(u,v) < d(v)$. So the question is when such an edge exists.
>
> First, suppose no negative cycle is reachable. Then every distance in $d^{(|V|-1)}$ is exact. Exact distances obey the triangle inequality, so no edge can lower one, the check row equals the previous row, and the answer is TRUE.
>
> Now suppose a negative cycle is reachable from s, and yet no edge on it can lower an estimate. The estimates on the cycle are finite, because s can reach the cycle. Each vertex's estimate is then at most the previous vertex's estimate plus the edge weight between them. Add these inequalities all the way around the cycle. Each estimate appears once on each side, so they cancel. You are left with 0 ≤ the total weight of the cycle. That says the cycle is not negative, which is a contradiction. So some edge on the cycle can still lower an estimate, the check row drops, and the answer is FALSE.

If there's a reachable negative cycle $\langle v_0..v_k=v_0\rangle$ and no edge could still be relaxed, then $d(v_i)\le d(v_{i-1})+w(v_{i-1},v_i)$ for all i, where d is the row $d^{(|V|-1)}$. Summing around the cycle, the d terms cancel and you get $0\le\sum w$, which contradicts the cycle being negative.

## Running time
Each round computes |V| entries, and each entry looks at the edges into one vertex. Over one round that is every edge once, so a round costs Θ(V + E). There are |V| rounds, so the total is **Θ(VE)** when E = Ω(V). In MCQs, pick **Θ(VE)** (prof's worksheet B1).

If you scan the whole of W for every entry, as you do by hand, a round costs Θ(V²) and the total is Θ(V³). That matches Θ(VE) on a dense graph, where E = Θ(V²).

## Worksheet-style twists
These follow the prof's worksheet pattern; see [[WS1 Shortest Paths - Solutions]].
1. **"In which round do the values stop changing?"** Write $d^{(k)}$ and $\pi^{(k)}$ for every k. The answer is the last k where the row changed. The next row is the first with no change.
2. **"For what values of w(x,y) is there a negative cycle?"** Every cycle through (x,y) = (a path y⇝x) + w(x,y). Take the **lightest** y⇝x path that doesn't use (x,y), call it P. Then there's a negative cycle **iff w(x,y) < −w(P)**. Name the cycle as P plus the edge.
   *Example (worksheet A2):* the lightest s⇝d path is s→b→c→a→d = −2, so the cycle weighs w(d,s) − 2. It's negative iff **w(d,s) < 2**.
3. **Zero-weight cycle:** the check row equals the previous row, and Bellman-Ford still returns **TRUE**.
4. **"After how many rounds is v correct?"** From row k on, where k is the fewest edges on a shortest path from s to v.
5. **Undirected graph with one negative edge:** replacing {u,v} by u→v and v→u creates a 2-cycle of weight 2w < 0, so BF **always returns FALSE**. (Shortest paths in undirected graphs with negative edges need different techniques.)
6. **Returns FALSE exactly when** a negative cycle is **reachable from s**, not "anywhere in the graph".

## 2-mark questions
> [!question]- Why does Bellman-Ford compute |V| − 1 rows?
> Some shortest path never repeats a vertex, so it has at most |V| − 1 edges. Row k is exact for every vertex whose shortest path has at most k edges.

> [!question]- How does Bellman-Ford detect a negative cycle?
> It computes one more row, $d^{(|V|)}$. If any entry drops below $d^{(|V|-1)}$, an edge can still be relaxed, so a negative cycle is reachable from s.

> [!question]- Bellman-Ford vs Dijkstra?
> BF: $O(VE)$, handles negative weights, detects negative cycles. Dijkstra: $O((V+E)\lg V)$, needs non-negative weights.

> [!question]- Can Bellman-Ford find a negative cycle that is not reachable from s?
> No. Vertices unreachable from s keep d = ∞ and never relax. To find any negative cycle, add a super-source with 0-weight edges to all vertices.
