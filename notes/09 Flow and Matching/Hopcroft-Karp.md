---
aliases: [Hopcroft Karp, HOPCROFT-KARP, Augmenting Path Matching, Alternating Path, Berge's Theorem, Symmetric Difference, CLRS 25.1]
tags: [daa, ch25, high-yield]
---
# Hopcroft-Karp Maximum Bipartite Matching (CLRS 25.1)
Back to [[00 Home]] · Simpler version: [[Bipartite Matching via Max Flow]] · Uses [[Breadth-First Search]] and [[Depth-First Search]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Find a maximum matching in a bipartite graph faster than the $O(VE)$ flow method. Hopcroft-Karp takes $O(\sqrt V\,E)$.
>
> **Idea.** A matching grows by one edge whenever you find an augmenting path. That is a path that starts and ends at unmatched vertices and alternates between edges outside and inside the matching. Flip every edge on the path, in for out, and you gain one edge. [[Bipartite Matching via Max Flow]] finds one such path per augmentation. Hopcroft-Karp finds many at once. In each phase it finds a maximal set of shortest augmenting paths that share no vertex, and it flips them all. The shortest path length grows every phase. After $\sqrt V$ phases the paths are so long that the matching is fewer than $\sqrt V$ edges short of maximum, so there are $O(\sqrt V)$ phases in total, each taking $O(E)$.

**$O(\sqrt V\,E)$**, faster than the $O(VE)$ flow approach.

## Definitions

> [!tip] Alternating and augmenting paths in plain words
> M is the current matching, a set of edges with no shared endpoints. An M-alternating path uses an edge outside M, then an edge in M, then an edge outside M, and so on. It may start with either kind. An M-augmenting path is an alternating path whose two end vertices are both unmatched. An unmatched vertex touches no edge of M, so the first and last edges are outside M. That's why the path has one more edge outside M than inside.
>
> $M\oplus P$ keeps the edges that are in exactly one of M and P. On an augmenting path P, this swaps the path's edges. The path's edges in M leave the matching, and its other edges join. Edges of M that are off the path stay. Every vertex inside the path is still matched exactly once, and the two unmatched ends become matched. You remove the path's M edges and add one more edge than you removed, so the matching grows by 1.

- **M-alternating path:** its edges alternate between being in M and not in M.
- **M-augmenting path:** an M-alternating path whose **both endpoints are unmatched**. It has odd length, with one more non-M edge than M edges.
- **Symmetric difference** $M\oplus P = (M - P)\cup(P-M)$.

> [!important] Augmenting-path lemma
> If P is an M-augmenting path, then $M\oplus P$ is a matching with $|M\oplus P| = |M|+1$.
> More generally, for vertex-disjoint augmenting paths $P_1..P_k$: $|M\oplus(P_1\cup\dots\cup P_k)| = |M|+k$.

> [!important] Corollary (Berge's theorem)
> M is a **maximum** matching ⟺ there is **no** M-augmenting path.

**Lemma:** if M and M* are matchings, $M\oplus M^*$ consists of disjoint simple paths and even cycles. If $|M^*|>|M|$, it contains at least $|M^*|-|M|$ vertex-disjoint M-augmenting paths.

## How it works, step by step
1. Start with an empty matching M.
2. Find the length of a shortest M-augmenting path. Run BFS from every unmatched vertex in L at once. Go from L to R only along edges outside M, and from R to L only along edges in M. Stop at the first layer that holds an unmatched vertex in R.
3. Find a maximal set of shortest augmenting paths that share no vertex. Use DFS through the BFS layers, and delete every vertex the DFS visits, whether or not it ends up on a path. Maximal means you can't add another path to the set. It doesn't mean the set is the largest possible.
4. Flip all the paths in the set at once. Every path edge that was in M leaves M, and every other path edge joins M.
5. Repeat steps 2 to 4 until BFS finds no augmenting path. M is then a maximum matching.

## Algorithm
```
HOPCROFT-KARP(G)
  M = ∅
  repeat
      let P = {P1, P2, ..., Pk} be a MAXIMAL set of vertex-disjoint
              SHORTEST M-augmenting paths
      M = M ⊕ (P1 ∪ P2 ∪ ... ∪ Pk)
  until P == ∅
  return M
```

**Reading the pseudocode**
- `M` is the matching. It starts as the empty set ∅.
- Each pass of the `repeat` loop is one phase.
- `P` is the set of paths found in this phase. They're all shortest M-augmenting paths, and no two share a vertex. MAXIMAL means that no other shortest augmenting path can join the set without sharing a vertex.
- `M = M ⊕ (P1 ∪ P2 ∪ ... ∪ Pk)` flips every path in P at once. The paths share no vertex, so the flips don't interfere. M grows by k, the number of paths.
- The loop stops when a phase finds no augmenting path, so P is empty. By Berge's theorem, M is then a maximum matching.

**One phase in O(E):**
1. Direct the edges: unmatched edges L→R, matched edges R→L.
2. **BFS** from all unmatched L vertices at once builds a layered DAG and finds the shortest augmenting-path length l (stop at the first layer that contains an unmatched R vertex).
3. **DFS** from the unmatched R vertices in the last layer back through the DAG, deleting used vertices, to find a maximal set of vertex-disjoint paths.

> [!tip] The phase count in plain words
> Each phase makes the shortest augmenting path longer. After $\sqrt V$ phases, every augmenting path left has more than $\sqrt V$ vertices. Compare the current matching M with a maximum matching $M^*$. The lemma above says that $M\oplus M^*$ holds at least $|M^*|-|M|$ augmenting paths that share no vertex. Each one uses more than $\sqrt V$ vertices, and the graph has only V vertices. So fewer than $\sqrt V$ of them fit, and M is fewer than $\sqrt V$ edges short of a maximum matching. Each later phase adds at least one edge, so fewer than $\sqrt V$ phases remain. That makes $O(\sqrt V)$ phases in total, each costing $O(E)$.

**Why $O(\sqrt V)$ phases:**
- **Lemma:** the shortest augmenting path length **strictly increases** after each phase.
- After $\sqrt V$ phases, every augmenting path has length > $\sqrt V$.
- $M^*\oplus M$ has ≥ $|M^*|-|M|$ vertex-disjoint augmenting paths, each with > $\sqrt V$ vertices, so $|M^*|-|M| < V/\sqrt V = \sqrt V$.
- Each phase adds ≥ 1, so at most $\sqrt V$ more phases. **Total $O(\sqrt V)$ phases × $O(E)$ = $O(\sqrt V E)$.**

## Worked example
L = {1, 2, 3, 4}, R = {a, b, c, d}. Edges: 1–a, 1–b, 2–a, 3–b, 3–c, 4–c, 4–d

**Phase 1** (M = ∅): every edge is an augmenting path of length 1. A maximal vertex-disjoint set (greedy): 1–a, 3–b, 4–c. **M = {1a, 3b, 4c}**, size 3. (It's maximal, not maximum: 2–a is blocked because a is used.)

**Phase 2:** the free vertices are 2 ∈ L and d ∈ R. BFS from 2:
2 →(unmatched) a →(matched) 1 →(unmatched) b →(matched) 3 →(unmatched) c →(matched) 4 →(unmatched) d (free!)
The shortest augmenting path is **2–a–1–b–3–c–4–d** (length 7).
$M\oplus P$: remove 1a, 3b, 4c; add 2a, 1b, 3c, 4d. **M = {2a, 1b, 3c, 4d}**, size 4, which is perfect.

**Phase 3:** no free vertices, so no augmenting path. Done.

## Related: Hall's theorem (may appear in class notes)
A bipartite graph has a matching that saturates L ⟺ for every $X\subseteq L$, $|N(X)|\ge|X|$.
Every d-regular bipartite graph (d ≥ 1) has a perfect matching.

## 2-mark questions
> [!question]- Define an augmenting path with respect to a matching M.
> A simple path that alternates between non-M and M edges and starts and ends at unmatched vertices.

> [!question]- What is |M ⊕ P| if P is an M-augmenting path?
> |M| + 1.

> [!question]- Running time of Hopcroft-Karp? Of the max-flow approach?
> $O(\sqrt V E)$ vs $O(VE)$.

> [!question]- What does each phase of Hopcroft-Karp compute?
> A **maximal** (not maximum) set of vertex-disjoint **shortest** augmenting paths, via BFS layering plus DFS.

> [!question]- Why does $M\oplus M^*$ consist only of paths and even cycles?
> Each vertex has degree ≤ 2 in it (≤ 1 edge from each matching), and the edges alternate between M and M*, so any cycle has even length.
