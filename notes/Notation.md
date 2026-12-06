---
aliases: [Notation, Symbols, Symbol Guide, How to read the notes, Pseudocode conventions]
tags: [daa, reference]
---
# Notation: how to read the symbols in these notes
Back to [[00 Home]] · Running times: [[Complexity Cheat Sheet]]

Every symbol in this vault comes from CLRS. This page lists them by where you meet them. Use your browser's or Obsidian's find (Ctrl+F) to jump to a symbol.

> [!warning] The same letter can mean different things
> CLRS reuses letters across chapters. Check which algorithm you are in before you read a symbol.
>
> | Symbol | In shortest paths, BFS, Dijkstra | In DFS | Elsewhere |
> |---|---|---|---|
> | `u.d` | **distance** estimate from the source to u | **discovery time**, the clock value when DFS first reaches u | Prim has no u.d. It uses `v.key`, the weight of one edge to the tree, not a distance |
> | `u.f` | | **finish time**, the clock value when DFS is done with u | `f(u,v)` is the **flow** on an edge |
> | `c` | | | `c(u,v)` is a **capacity** in flow. `c[i,j]` is the **LCS table**. `c` is a **constant** in O-notation proofs |
> | `w` | `w(u,v)` is an **edge weight** | | `w(i,j)` in optimal BSTs is a **sum of probabilities** |
> | `π` | `u.π` is u's **parent** in the tree | `u.π` is u's parent in the DFS forest | `Π` (capital) is the **predecessor matrix** in Floyd-Warshall |
> | `s` | the **source** vertex | | `s[i,j]` is the **split table** in matrix-chain. `S` is a set |

---

## Graphs
| You see | Say it as | Meaning |
|---|---|---|
| $G = (V, E)$ | "graph G with vertex set V and edge set E" | A graph is two sets. V holds the vertices (nodes). E holds the edges (links). |
| $\|V\|$, $\|E\|$ | "the number of vertices", "the number of edges" | Vertical bars around a set mean "how many items it has". |
| $O(V + E)$ | "order V plus E" | Inside O, Θ, and Ω, CLRS drops the bars. $O(V+E)$ means $O(\|V\|+\|E\|)$. |
| $(u, v)$ | "the edge from u to v" | In a directed graph the order matters. $(u,v)$ goes from u to v. |
| `s→a 4` | "an edge from s to a with weight 4" | How the notes list a directed weighted graph. |
| `A–B 7` | "an edge between A and B with weight 7" | How the notes list an undirected weighted graph. |
| $u \to v$ | "u to v" | One edge. |
| $s \leadsto v$ or `s⇝v` | "a path from s to v" | Any number of edges, possibly zero. |
| $u \overset{p}{\leadsto} v$ | "path p from u to v" | Gives the path a name, p. |
| `G.V`, `G.E` | "G's vertices", "G's edges" | Pseudocode way of writing V and E. |
| `G.Adj[u]` or `Adj[u]` | "u's adjacency list" | The list of vertices that u has an edge to. |
| $G^T$ | "G transpose" | G with every edge reversed. Used in [[Strongly Connected Components]]. |
| $\langle v_0, v_1, \dots, v_k \rangle$ | "the sequence v0, v1, up to vk" | Angle brackets mean an ordered list, here a path. |
| $V = L \cup R$ | "V splits into left side L and right side R" | A bipartite graph. Every edge joins a vertex in L to a vertex in R. |
| WHITE, GRAY, BLACK | | BFS and DFS colours. WHITE means not yet seen. GRAY means seen but not finished. BLACK means finished. |

## Shortest paths (Ch 22, 23)
| You see | Meaning |
|---|---|
| $w(u,v)$ | The weight of edge (u,v). It can be negative. |
| $w(p)$ | The weight of path p, the sum of its edge weights. |
| $\delta(u,v)$ | "delta of u, v". The **true** shortest-path weight from u to v. It is ∞ if no path exists and $-\infty$ if some path from u to v can pass through a negative-weight cycle. |
| `v.d` | The algorithm's **current estimate** of $\delta(s,v)$. It starts at ∞ (0 for the source) and only goes down. When an algorithm finishes with its conditions met (no reachable negative cycle, and for Dijkstra no negative edges), $v.d = \delta(s,v)$. |
| `v.π` | "v's pi", v's **predecessor**: the vertex just before v on the best path found so far. Follow π backwards from v to s to read off the path. |
| `π: y←s, z←y` | Shorthand in the worked examples. `y←s` means `y.π = s`, so the tree has an edge from s to y. |
| NIL | No value. `v.π = NIL` means v has no parent yet, or v is the source. |
| RELAX(u, v, w) | Check whether going through u gives v a shorter path. If $u.d + w(u,v) < v.d$, set $v.d = u.d + w(u,v)$ and $v.π = u$. See [[Shortest Paths and Relaxation]]. |
| $D^{(k)}$, $d_{ij}^{(k)}$ | Floyd-Warshall. The matrix of shortest distances from i to j when only vertices 1 to k may appear in the middle of a path. $D^{(0)}$ is the edge-weight matrix. $D^{(n)}$ is the answer. |
| $\Pi^{(k)}$, $\pi_{ij}^{(k)}$ | Floyd-Warshall's predecessor matrix. $\pi_{ij}$ is the vertex just before j on the best i-to-j path. |
| $d^{(k)}(v)$, $\pi^{(k)}(v)$ | Bellman-Ford. The shortest distance from s to v using at most k edges, and the vertex just before v on that path. W is the weight matrix. See [[Bellman-Ford#The matrix method: d(k) and π(k)]]. |
| $L^{(m)}$ | Shortest distances using at most m edges, in [[APSP via Matrix Multiplication and Johnson]]. |
| $h(v)$, $\hat w(u,v)$ | Johnson's algorithm. h is a height for each vertex, and $\hat w$ ("w hat") is the reweighted edge, $w(u,v) + h(u) - h(v)$. |

## Depth-first search (Ch 20.3)
| You see | Meaning |
|---|---|
| `time` | A global clock. It goes up by 1 each time DFS discovers or finishes a vertex. |
| `u.d` | Discovery time. The clock value when u turns GRAY. |
| `u.f` | Finish time. The clock value when u turns BLACK. |
| `1/8` next to a vertex | The worksheets write timestamps as d/f. Here u.d = 1 and u.f = 8. |
| tree, back, forward, cross | The four edge types DFS sorts edges into. See [[Depth-First Search]]. |

## Minimum spanning trees (Ch 21)
| You see | Meaning |
|---|---|
| A | The set of edges chosen so far. It is always part of some MST. |
| $(S, V - S)$ | A **cut**: split the vertices into a group S and everything else. |
| light edge | The cheapest edge that crosses a cut. |
| `v.key` | Prim's algorithm. The weight of the cheapest edge joining v to the tree so far. |
| MAKE-SET, FIND-SET, UNION | Kruskal's disjoint-set operations. FIND-SET(u) names u's group. UNION merges two groups. |

## Flow and matching (Ch 24, 25)
| You see | Meaning |
|---|---|
| s, t | Source and sink. Flow starts at s and ends at t. |
| $c(u,v)$ | Capacity. The most flow the edge can carry. |
| $f(u,v)$ | Flow. How much the edge carries right now. |
| `12/16` on an edge | Flow 12 out of capacity 16. |
| $\|f\|$ | The value of flow f: the net flow out of s, which is the flow leaving s minus the flow entering s. Here the bars mean "value", not "count". |
| $c_f(u,v)$ | Residual capacity. How much more you can push from u to v. For a real edge it is $c(u,v) - f(u,v)$. For a reverse edge it is the flow you could cancel, $f(v,u)$. |
| $G_f$, $E_f$ | The residual graph and its edges. It contains every edge with $c_f > 0$. |
| $(S, T)$ | A cut that puts s in S and t in T. Its capacity is the total capacity of edges from S to T. |
| M, $\|M\|$ | A matching (a set of edges with no shared endpoints) and its size. |
| $M \oplus P$ | Symmetric difference: edges in exactly one of M and P. In [[Hopcroft-Karp]] this flips an augmenting path, so the matching grows by 1. |

## Dynamic programming and greedy (Ch 14, 15)
| You see | Meaning |
|---|---|
| $m[i,j]$, $s[i,j]$ | Matrix-chain. The fewest scalar multiplications for $A_i \cdots A_j$, and the best split point k. |
| $p_{i-1} \times p_i$ | The dimensions of matrix $A_i$. |
| $c[i,j]$, `b[i,j]` | LCS. The length of the longest common subsequence of the first i letters of X and the first j letters of Y. The arrow in b shows where the value came from: ↖ means the letters matched, ↑ means "from the row above", ← means "from the cell to the left". |
| $e[i,j]$, $w(i,j)$, `root[i,j]` | Optimal BST. The expected search cost for keys $k_i$ to $k_j$, the total probability of that range, and the best root. |
| $p_i$, $q_i$ | Optimal BST. The probability of searching for key $k_i$, and for a missing value that falls in gap $d_i$. |
| $a_i$, $s_i$, $f_i$ | Activity selection. Activity i starts at $s_i$ and finishes at $f_i$. |
| `c.freq`, $d_T(c)$ | Huffman. How often character c appears, and its depth in tree T, which equals its codeword length. |
| $B(T)$ | Huffman. The total bits needed to encode the file with tree T. |

## Running times and recurrences (Ch 3, 4)
| You see | Say it as | Meaning |
|---|---|---|
| $O(g(n))$ | "big O of g" | Grows **at most** like g. An upper bound. |
| $\Omega(g(n))$ | "big omega of g" | Grows **at least** like g. A lower bound. |
| $\Theta(g(n))$ | "theta of g" | Grows **exactly** like g, up to a constant factor. Both bounds hold. |
| $o(g(n))$, $\omega(g(n))$ | "little o", "little omega" | Strictly slower than g, strictly faster than g. |
| $f(n) = O(g(n))$ | "f is O of g" | The `=` here means "belongs to", not equality. |
| $c$, $n_0$ | | The constant and the starting point in a definition. "For all $n \ge n_0$, $f(n) \le c \cdot g(n)$." |
| $\lg n$ | "log n" | $\log_2 n$. CLRS always means base 2. |
| $\lg^k n$ | "log n to the k" | $(\lg n)^k$, not lg applied k times. |
| $n^{\lg 7}$ | | About $n^{2.81}$. $\lg 7 \approx 2.81$. |
| $\lceil x \rceil$, $\lfloor x \rfloor$ | "ceiling", "floor" | Round x up, round x down. |
| $T(n)$ | "T of n" | The running time on an input of size n. |
| $T(n) = aT(n/b) + f(n)$ | | Split into a subproblems of size n/b, and spend f(n) outside the recursive calls. See [[Master Theorem]]. |
| $n^{\log_b a}$ | | The [[Master Theorem]] compares f(n) against this term. |
| $\epsilon$ | "epsilon" | Some small positive constant. |
| $\sum_{i=1}^{n} x_i$ | "sum from i = 1 to n" | $x_1 + x_2 + \dots + x_n$. |
| $f \prec g$ | "f grows slower than g" | Used when ordering functions by growth. |
| $\approx$ | "approximately" | |
| $E[X]$ | "the expected value of X" | The average over the algorithm's random choices. Used in [[Randomized Select]]. |

## Logic and sets
| You see | Meaning |
|---|---|
| $\in$, $\notin$ | "is in", "is not in". $v \in V$ means v is a vertex of G. |
| $\subseteq$ | "is a subset of". Every item of the left set is in the right set. |
| $\cup$, $\cap$ | Union (items in either set), intersection (items in both). |
| $A - B$ | The items in A that are not in B. |
| ∅ | The empty set. |
| ∞ | Infinity. In a distance table it means "no path found yet". |
| $\forall$, $\exists$ | "for all", "there exists". |
| $\iff$ or ⟺ | "if and only if". Each side implies the other. |
| $\Rightarrow$ | "implies". |
| $\land$, $\lor$, $\lnot$ | AND, OR, NOT, in the satisfiability problems of [[NP-Completeness]]. |
| A ≤p B | "A reduces to B in polynomial time". A is no harder than B: a fast algorithm for B gives a fast algorithm for A. See [[Polynomial-Time Reductions]]. |
| ∎ | End of proof. |
| ✓ | The notes use this to mark a check that passed. |

## Pseudocode conventions
CLRS pseudocode is not any real language. These rules cover everything in the vault.

| You see | Meaning |
|---|---|
| `x = 5` | Assign 5 to x. |
| `x == 5` | Test whether x equals 5. |
| Indentation | Shows which lines belong to a loop or an `if`. There are no braces. |
| `// text` | A comment. |
| `A[1..n]` | An array with positions 1 to n. CLRS arrays start at 1, not 0. |
| `A[i..j]` | The part of A from position i to position j. |
| `x.attr` | The attribute attr of object x. `v.d` is the d value stored on vertex v. |
| `for each v in G.Adj[u]` | Loop over every vertex that u has an edge to. |
| UPPER-CASE-NAME(args) | A procedure call, such as RELAX(u, v, w) or EXTRACT-MIN(Q). |
| Q | A queue. In BFS it is first-in first-out. In Dijkstra and Prim it is a min-priority queue keyed on d or key. In HUFFMAN it is a min-priority queue keyed on freq. |
| INSERT, EXTRACT-MIN, DECREASE-KEY | Priority-queue operations. Add an item, remove the smallest item, lower an item's key. |
| ENQUEUE, DEQUEUE | Add to the back of a FIFO queue, remove from the front. |
| `return` | End the procedure and hand back a value. |

---

## Reading a worked example
Here is a row from the Dijkstra trace in [[Dijkstra's Algorithm]]:

| Extract | d | Relaxations |
|---|---|---|
| y | 5 | t = 8, x = 14, z = 7 |

Read it like this. The algorithm removed y from the queue, and y's distance from the source is 5. It then checked each edge leaving y. Going through y gives t a distance of 8, x a distance of 14, and z a distance of 7, so those three estimates went down. Their π values became y.
