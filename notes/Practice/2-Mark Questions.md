---
aliases: [Section A, Short Answer, 2 Mark Questions, Rapid Fire]
tags: [daa, practice]
---
# Section A Drill: 2-Mark Questions
Back to [[00 Home]] · Long answers: [[10-Mark Problems]]

Cover the answer, say it out loud, then expand the fold. Each topic heading links to the full note. More questions sit at the bottom of every topic note.

> [!info] MCQ practice
> The prof's worksheets use **multiple choice** for short questions. MCQ banks (about 60 questions): [[WS1 Shortest Paths - Solutions#Part B: MCQs]] · [[Set - Shortest Paths (worksheet style)#Part B: Multiple-choice questions]] · [[Set - DFS, Topo, SCC (worksheet style)#Part B: Multiple-choice questions]] · [[Set - MST (worksheet style)#Part B: MCQs]] · [[Set - Flow and Matching (worksheet style)#Part B: MCQs]]

## [[Asymptotic Notation]]
> [!question]- Is $n^2 = o(n^2)$?
> No. $\lim n^2/n^2 = 1 \ne 0$. (It's $\Theta(n^2)$.)

> [!question]- Arrange: $n\lg n$, $n^{1.5}$, $2^{\lg n}$, $\lg(n!)$, $\sqrt n$, $(\lg n)^2$
> $(\lg n)^2 \prec \sqrt n \prec 2^{\lg n} (= n) \prec n\lg n = \Theta(\lg(n!)) \prec n^{1.5}$

> [!question]- Find c and $n_0$ to show $5n^2 - 3n + 2 = O(n^2)$.
> $5n^2-3n+2 \le 5n^2 + 2n^2 = 7n^2$ for $n\ge1$, so $c=7$, $n_0=1$.

## [[Master Theorem]] / [[Recursion Tree Method]] / [[Substitution Method]]
> [!question]- Solve $T(n) = 3T(n/2) + n$.
> $n^{\lg 3}\approx n^{1.585}$, and $n = O(n^{1.585-\epsilon})$. Case 1: $\Theta(n^{\lg 3})$.

> [!question]- Solve $T(n)=2T(n/2)+n^2$.
> Case 3, regularity $2(n/2)^2 = n^2/2 \le \tfrac12 n^2$. Answer $\Theta(n^2)$.

> [!question]- Solve $T(n) = T(n-1) + n$. Does the master theorem apply?
> No, it isn't of the form $aT(n/b)$. Expanding gives $\sum k = \Theta(n^2)$.

> [!question]- Solve $T(n)=T(\sqrt n)+1$.
> $m=\lg n$: $S(m) = S(m/2)+1 = \Theta(\lg m)$, so $T(n) = \Theta(\lg\lg n)$.

> [!question]- Solve $T(n) = 8T(n/2)+n^3\lg n$ (4th ed).
> $n^{\log_2 8} = n^3$. Case 2 with k = 1: $\Theta(n^3\lg^2 n)$.

## [[Strassen's Algorithm]] / [[Matrix Multiplication]]
> [!question]- Number of multiplications and additions in Strassen?
> 7 multiplications, 18 additions/subtractions of $n/2\times n/2$ matrices.

> [!question]- Strassen's recurrence and solution?
> $7T(n/2)+\Theta(n^2) = \Theta(n^{\lg 7}) \approx n^{2.81}$.

## [[Quicksort Partition]] / [[Randomized Select]] / [[Median of Medians]]
> [!question]- After PARTITION(⟨13, 19, 9, 5, 12, 8, 7, 4, 21, 2, 6, 11⟩), what is the array?
> Pivot 11: ⟨9, 5, 8, 7, 4, 2, 6, **11**, 21, 13, 19, 12⟩, returns index 8.

> [!question]- Worst-case time of RANDOMIZED-SELECT? Of SELECT?
> $\Theta(n^2)$; $\Theta(n)$.

> [!question]- Recurrence for SELECT (groups of 5)?
> $T(n)\le T(\lceil n/5\rceil) + T(7n/10+6) + O(n) = \Theta(n)$.

## [[Binary Search Tree]]
> [!question]- Which tree walk outputs a BST in sorted order, and how long does it take?
> Inorder, $\Theta(n)$.

## [[Dynamic Programming]] / [[Matrix Chain Multiplication]] / [[Longest Common Subsequence]] / [[Optimal Binary Search Tree]]
> [!question]- Write the MCM recurrence.
> $m[i,j]=\min_{i\le k<j}(m[i,k]+m[k+1,j]+p_{i-1}p_kp_j)$, with $m[i,i]=0$.

> [!question]- Write the LCS recurrence.
> $c[i,j]=0$ if $i=0$ or $j=0$; $c[i-1,j-1]+1$ if $x_i=y_j$; otherwise $\max(c[i-1,j],c[i,j-1])$.

> [!question]- Write the OBST recurrence.
> $e[i,i-1]=q_{i-1}$; $e[i,j]=\min_{i\le r\le j}(e[i,r-1]+e[r+1,j]+w(i,j))$.

> [!question]- Name the two ingredients of DP.
> Optimal substructure and overlapping subproblems.

## [[Greedy Algorithms]] / [[Activity Selection]] / [[Huffman Codes]] / [[Fractional vs 0-1 Knapsack]]
> [!question]- Greedy criterion for activity selection?
> Earliest finish time.

> [!question]- Complexity of Huffman?
> $O(n\lg n)$.

> [!question]- Why does greedy fail for 0-1 knapsack?
> You can't take fractions, so the best-ratio item may waste capacity. W = 50 example: greedy 160 vs optimal 220.

## [[Graph Representations]] / [[Breadth-First Search]] / [[Depth-First Search]]
> [!question]- BFS and DFS complexity with adjacency lists? With a matrix?
> $\Theta(V+E)$; $\Theta(V^2)$.

> [!question]- Name the four DFS edge types. Which appear in undirected graphs?
> Tree, back, forward, cross. Undirected: only tree and back.

> [!question]- What does a back edge tell you?
> The graph has a cycle. A directed graph is acyclic iff DFS finds no back edge.

> [!question]- State the parenthesis theorem.
> For any u, v, the intervals [u.d, u.f] and [v.d, v.f] are either disjoint or one contains the other.

## [[Topological Sort]] / [[Strongly Connected Components]]
> [!question]- How do you topologically sort with DFS?
> Output the vertices in decreasing finish time (prepend each vertex to a list as it finishes). $\Theta(V+E)$.

> [!question]- Steps of the SCC algorithm?
> DFS(G) for finish times; compute $G^T$; DFS($G^T$) in decreasing finish order. Each tree is an SCC.

## [[Minimum Spanning Tree]] / [[Kruskal's Algorithm]] / [[Prim's Algorithm]]
> [!question]- Kruskal and Prim complexities?
> Kruskal $O(E\lg V)$. Prim $O(E\lg V)$ with a binary heap, $O(E+V\lg V)$ with a Fibonacci heap.

> [!question]- What is a light edge?
> A minimum-weight edge crossing a given cut.

> [!question]- How many edges does an MST have?
> $|V|-1$.

## [[Bellman-Ford]] / [[DAG Shortest Paths]] / [[Dijkstra's Algorithm]] / [[Floyd-Warshall]]
> [!question]- Complexities: BF, DAG-SP, Dijkstra (binary heap), Floyd-Warshall?
> $O(VE)$, $\Theta(V+E)$, $O((V+E)\lg V)$, $\Theta(V^3)$.

> [!question]- Which algorithms allow negative edges?
> Bellman-Ford, DAG-SP, Floyd-Warshall. Not Dijkstra.

> [!question]- Write the RELAX procedure.
> If $v.d > u.d + w(u,v)$, then set $v.d = u.d + w(u,v)$ and $v.\pi = u$.

> [!question]- Write the Floyd-Warshall recurrence.
> $d^{(k)}_{ij} = \min(d^{(k-1)}_{ij}, d^{(k-1)}_{ik}+d^{(k-1)}_{kj})$.

## [[Flow Networks]] / [[Ford-Fulkerson]] / [[Max-Flow Min-Cut Theorem]] / [[Edmonds-Karp]]
> [!question]- Define residual capacity.
> $c_f(u,v) = c(u,v) - f(u,v)$ for original edges, $f(v,u)$ for reverse edges.

> [!question]- Ford-Fulkerson vs Edmonds-Karp complexity?
> $O(E|f^*|)$ vs $O(VE^2)$.

> [!question]- How do you find a min cut after computing a max flow?
> S = vertices reachable from s in the final residual network. The cut edges are the original edges from S to V−S.

> [!question]- When does Ford-Fulkerson stop?
> When there is no augmenting path in $G_f$.

## [[Bipartite Matching via Max Flow]] / [[Hopcroft-Karp]] / [[Stable Marriage]]
> [!question]- Hopcroft-Karp complexity?
> $O(\sqrt V E)$.

> [!question]- What is an augmenting path (matching)?
> An alternating path between two unmatched vertices.

> [!question]- Gale-Shapley complexity and number of proposals?
> $O(n^2)$, at most $n^2$ proposals.

> [!question]- Who does Gale-Shapley favour?
> The proposers: each gets their best valid partner. Responders get their worst valid partner.

## [[NP-Completeness]] / [[Polynomial-Time Reductions]]
> [!question]- Define NP-complete.
> In NP, and every NP problem reduces to it in polynomial time.

> [!question]- Give an easy/hard pair of similar problems.
> Euler tour (P) vs Hamiltonian cycle (NPC). Shortest vs longest simple path. 2-CNF vs 3-CNF SAT.

> [!question]- If any NPC problem is in P, then?
> P = NP.

> [!question]- To show X is NP-hard, which reduction do you give?
> Known NPC problem ≤p X.
