---
aliases: [Cheat Sheet, Complexities, Running Times, Formula Sheet]
tags: [daa, revision]
---
# Complexity and Formula Cheat Sheet
Back to [[00 Home]]

## Divide and conquer
| Algorithm | Recurrence | Time |
|---|---|---|
| [[Matrix Multiplication]] (naive / recursive) | $8T(n/2)+\Theta(1)$ | $\Theta(n^3)$ |
| [[Strassen's Algorithm]] | $7T(n/2)+\Theta(n^2)$ | $\Theta(n^{\lg 7})\approx n^{2.81}$ |
| Merge sort | $2T(n/2)+\Theta(n)$ | $\Theta(n\lg n)$ |
| Binary search | $T(n/2)+\Theta(1)$ | $\Theta(\lg n)$ |
| [[Quicksort Partition\|Quicksort]] | worst $T(n-1)+\Theta(n)$ | worst $\Theta(n^2)$, expected $\Theta(n\lg n)$ |
| [[Randomized Select]] | | expected $\Theta(n)$, worst $\Theta(n^2)$ |
| [[Median of Medians\|SELECT]] | $T(n/5)+T(7n/10+6)+O(n)$ | worst $\Theta(n)$ |
| [[Binary Search Tree\|Inorder walk]] | $T(k)+T(n-k-1)+d$ | $\Theta(n)$ |

**[[Master Theorem]]** for $T(n)=aT(n/b)+f(n)$, comparing with $n^{\log_b a}$:
1. $f = O(n^{\log_b a-\epsilon})$ → $\Theta(n^{\log_b a})$
2. $f=\Theta(n^{\log_b a}\lg^k n)$, $k\ge0$ → $\Theta(n^{\log_b a}\lg^{k+1}n)$
3. $f=\Omega(n^{\log_b a+\epsilon})$ and $af(n/b)\le cf(n)$ → $\Theta(f(n))$

## Dynamic programming
| Problem | Recurrence | Time / Space |
|---|---|---|
| [[Matrix Chain Multiplication]] | $m[i,j]=\min_k m[i,k]+m[k+1,j]+p_{i-1}p_kp_j$ | $\Theta(n^3)$ / $\Theta(n^2)$ |
| [[Longest Common Subsequence]] | match $c[i-1,j-1]+1$; else $\max(c[i-1,j],c[i,j-1])$ | $\Theta(mn)$ / $\Theta(mn)$ |
| [[Optimal Binary Search Tree]] | $e[i,j]=\min_r e[i,r-1]+e[r+1,j]+w(i,j)$ | $\Theta(n^3)$ / $\Theta(n^2)$ |

## Greedy
| Problem | Greedy rule | Time |
|---|---|---|
| [[Activity Selection]] | earliest finish | $\Theta(n)$ sorted, $O(n\lg n)$ otherwise |
| [[Fractional vs 0-1 Knapsack\|Fractional knapsack]] | max $v/w$ | $O(n\lg n)$ |
| [[Huffman Codes]] | merge the two smallest frequencies | $O(n\lg n)$ |

## Graphs
| Algorithm | Time | Notes |
|---|---|---|
| [[Breadth-First Search\|BFS]] | $O(V+E)$ | unweighted shortest paths |
| [[Depth-First Search\|DFS]] | $\Theta(V+E)$ | timestamps, edge classes |
| [[Topological Sort]] | $\Theta(V+E)$ | decreasing finish time |
| [[Strongly Connected Components\|SCC]] | $\Theta(V+E)$ | DFS(G), $G^T$, DFS in decreasing f |
| [[Kruskal's Algorithm\|Kruskal]] | $O(E\lg V)$ | union-find |
| [[Prim's Algorithm\|Prim]] | $O(E\lg V)$ binary heap; $O(E+V\lg V)$ Fibonacci; $O(V^2)$ array | |
| [[Bellman-Ford]] | $\Theta(VE)$ | negative edges, detects negative cycles |
| [[DAG Shortest Paths\|DAG-SP]] | $\Theta(V+E)$ | negative edges OK, no cycles |
| [[Dijkstra's Algorithm\|Dijkstra]] | $O((V+E)\lg V)$ binary heap; $O(V\lg V+E)$ Fibonacci; $O(V^2)$ array | non-negative weights only |
| [[Floyd-Warshall]] | $\Theta(V^3)$ time; $\Theta(V^2)$ space in place | all pairs, negative edges OK |
| [[APSP via Matrix Multiplication and Johnson\|Slow APSP (matrix mult.)]] | $\Theta(V^4)$ | |
| [[APSP via Matrix Multiplication and Johnson\|Repeated squaring]] | $\Theta(V^3\lg V)$ | ⌈lg(V−1)⌉ squarings |
| [[APSP via Matrix Multiplication and Johnson\|Johnson]] | $O(V^2\lg V+VE)$ Fibonacci; $O(VE\lg V)$ binary | $\hat w = w + h(u) - h(v)$ |
| [[Ford-Fulkerson]] | $O(E\lvert f^*\rvert)$ | integer capacities |
| [[Edmonds-Karp]] | $O(VE^2)$ | BFS augmenting paths |
| [[Bipartite Matching via Max Flow\|Matching via FF]] | $O(VE)$ | unit capacities |
| [[Hopcroft-Karp]] | $O(\sqrt V E)$ | $O(\sqrt V)$ phases × $O(E)$ |
| [[Stable Marriage\|Gale-Shapley]] | $O(n^2)$ | ≤ $n^2$ proposals |

**Dijkstra operation counts:** EXTRACT-MIN = |V|, DECREASE-KEY ≤ |E|, INSERT = |V|. **Bellman-Ford:** (V−1)·E calls to RELAX. With early termination, k+1 passes if every shortest path has ≤ k edges.

## Theorems to name-drop in answers
- **Cut property** (Thm 21.1): a light edge crossing a cut that respects A is safe.
- **Path-relaxation property:** relaxing a shortest path's edges in order gives correct d.
- **Parenthesis theorem / white-path theorem** (DFS).
- **Acyclic ⟺ no back edges** (Lemma 20.11).
- **Max-flow min-cut** (Thm 24.6): max flow ⟺ no augmenting path ⟺ |f| = c(S,T).
- **Integrality theorem** (Thm 24.10).
- **Berge:** M is maximum ⟺ there is no M-augmenting path.
- **Gale-Shapley:** stable, proposer-optimal, $O(n^2)$.
- **NP:** if any NPC problem ∈ P, then P = NP.

## Famous textbook answers (if CLRS examples come up)
| Example | Answer |
|---|---|
| MCM ⟨30,35,15,5,10,20,25⟩ | 15125, $((A_1(A_2A_3))((A_4A_5)A_6))$ |
| LCS ABCBDAB / BDCABA | length 4, BCBA |
| OBST (p .15 .10 .05 .10 .20) | 2.75, root $k_2$ |
| Huffman a45 b13 c12 d16 e9 f5 | 224 |
| Fig 24.1 max flow | 23 |
| CLRS MST graph (a–i) | 37 |
| Dijkstra s,t,x,y,z | 0, 8, 9, 5, 7 |
| Bellman-Ford s,t,x,y,z | 0, 2, 4, 7, −2 |
