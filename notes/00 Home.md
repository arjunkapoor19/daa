---
aliases: [Home, Index, MOC, DAA Endterm]
tags: [daa, moc]
---
# CSD319 DAA: Endterm Prep Home

**Exam:** 50 marks.
- **Section A:** 10–15 short questions × 2 marks, from the whole syllabus.
- **Section B:** 2–3 questions × 10 marks, from **post-midsem** topics only.

Source: CLRS 4th edition + class notes.

> [!warning] Prof's notes
> - **Chapter 32 (string matching) is NOT in the exam.** Skip it.
> - **Chapter 34 (NP):** only the first four pages, 2–3 marks total → [[NP-Completeness]]

**Revision tools:** [[Complexity Cheat Sheet]] · [[2-Mark Questions]] · [[10-Mark Problems]]

> [!tip] New to the symbols?
> Start with [[Notation]]. It explains every symbol in these notes: $G=(V,E)$, $u.d$, $v.\pi$, $\delta(s,v)$, $\Theta$, $\lg$, the pseudocode rules, and how to read the trace tables. Every algorithm note opens with an "idea in plain words" box and numbered steps before the pseudocode.

## Prof's worksheets (closest to the real exam format)
| Worksheet | Solutions | More in the same pattern |
|---|---|---|
| Shortest paths (Dijkstra, Bellman-Ford, DAG, Floyd-Warshall + 20 MCQs) | [[WS1 Shortest Paths - Solutions]] | [[Set - Shortest Paths (worksheet style)]] |
| DFS, topological sort, SCC | [[WS2 DFS, Topological Sort, SCC - Solutions]] | [[Set - DFS, Topo, SCC (worksheet style)]] |
| (no worksheet yet) MST | | [[Set - MST (worksheet style)]] |
| (no worksheet yet) Flow and matching | | [[Set - Flow and Matching (worksheet style)]] |

> [!tip] What the worksheets tell us about the exam
> - **Section A probably includes MCQs.** They mostly test running times (with a specific data structure: binary vs Fibonacci heap, adjacency lists vs matrix), recurrences (FW, transitive closure), and one-step computations (δ(s,c) on a 5-edge graph, one FW update).
> - **Section B subjective questions come in (a)/(b)/(c) parts:** (a) a full trace with d and π after **every** step, (b) the tree or path, (c) a twist: construct a counterexample (Dijkstra with ≤ 4 vertices), "for what values of w(x,y) is there a negative cycle?", "what change makes it compute longest paths?", or "how do you detect a negative cycle?".
> - The worksheets include topics outside the listed sections (Johnson's algorithm, repeated squaring from 23.1/23.3), so know their **running times and formulas**: [[APSP via Matrix Multiplication and Johnson]].
> - DFS questions use the CLRS conventions: the main loop and adjacency lists in alphabetical order, timestamps written d/f.

---

## Syllabus map (click any topic)

### Foundations: 1.1, 3.1, 3.2
- [[Algorithms Basics]]: what an algorithm is, correctness, instances
- [[Asymptotic Notation]]: O, Ω, Θ, o, ω definitions and proofs

### Divide and conquer: 4.1–4.6 → [[Divide and Conquer]]
- 4.1 [[Matrix Multiplication]]: $8T(n/2)$, so $\Theta(n^3)$
- 4.2 [[Strassen's Algorithm]]: 7 products, $\Theta(n^{\lg 7})$
- 4.3 [[Substitution Method]]: guess + induction, and the subtract-a-term trick
- 4.4 [[Recursion Tree Method]]: sum the levels
- 4.5 [[Master Theorem]] ⭐ the three cases, including 4e's $\lg^k$ case 2
- 4.6 [[Master Theorem Proof]]: the two lemmas, at sketch level

### Sorting, selection, trees: 7.1, 9.2, 9.3, 12.1
- 7.1 [[Quicksort Partition]]: PARTITION trace and loop invariant
- 9.2 [[Randomized Select]]: expected $\Theta(n)$
- 9.3 [[Median of Medians]] ⭐ groups of 5, why 3 fails
- 12.1 [[Binary Search Tree]]: BST property, inorder walk $\Theta(n)$

### Dynamic programming: 14.2, 14.4, 14.5 → [[Dynamic Programming]]
- 14.2 [[Matrix Chain Multiplication]] ⭐
- 14.4 [[Longest Common Subsequence]] ⭐
- 14.5 [[Optimal Binary Search Tree]] ⭐

### Greedy: 15.1–15.3 → [[Greedy Algorithms]]
- 15.1 [[Activity Selection]]
- 15.2 [[Greedy Algorithms]] (elements) + [[Fractional vs 0-1 Knapsack]]
- 15.3 [[Huffman Codes]] ⭐

### Elementary graph algorithms: 20.1–20.5
- 20.1 [[Graph Representations]]
- 20.2 [[Breadth-First Search]] ⭐
- 20.3 [[Depth-First Search]] ⭐ edge classification, parenthesis theorem
- 20.4 [[Topological Sort]]
- 20.5 [[Strongly Connected Components]] ⭐

### Minimum spanning trees: 21.1, 21.2
- 21.1 [[Minimum Spanning Tree]] ⭐ the cut property
- 21.2 [[Kruskal's Algorithm]] · [[Prim's Algorithm]]

### Single-source shortest paths: 22.1–22.3 → [[Shortest Paths and Relaxation]]
- 22.1 [[Bellman-Ford]] ⭐
- 22.2 [[DAG Shortest Paths]]
- 22.3 [[Dijkstra's Algorithm]] ⭐

### All-pairs shortest paths: 23.2
- 23.2 [[Floyd-Warshall]] ⭐
- 23.1 / 23.3 [[APSP via Matrix Multiplication and Johnson]]: not in the listed sections, but asked in the worksheet MCQs

### Maximum flow: 24.1–24.3
- 24.1 [[Flow Networks]]
- 24.2 [[Ford-Fulkerson]] · [[Max-Flow Min-Cut Theorem]] ⭐ · [[Edmonds-Karp]] ⭐
- 24.3 [[Bipartite Matching via Max Flow]]

### Matchings in bipartite graphs: 25.1, 25.2
- 25.1 [[Hopcroft-Karp]] ⭐
- 25.2 [[Stable Marriage]] ⭐ Gale-Shapley

### NP-completeness: 34 intro (+34.1, 34.5 only if covered in class)
- [[NP-Completeness]]: P, NP, NPC, NP-hard, easy/hard pairs
- [[Polynomial-Time Reductions]]

⭐ = high-yield (likely 10-mark material or a frequent 2-mark question).

---

## Suggested study plan
1. **Day 1, Section B core:** [[Dijkstra's Algorithm]], [[Bellman-Ford]], [[Floyd-Warshall]], [[DAG Shortest Paths]]. Attempt **Worksheet 1 cold**, check against [[WS1 Shortest Paths - Solutions]], then do [[Set - Shortest Paths (worksheet style)]].
2. **Day 2, graphs:** [[Depth-First Search]], [[Topological Sort]], [[Strongly Connected Components]]: Worksheet 2, then [[Set - DFS, Topo, SCC (worksheet style)]]. Then [[Kruskal's Algorithm]], [[Prim's Algorithm]] → [[Set - MST (worksheet style)]]. Then [[Edmonds-Karp]], [[Max-Flow Min-Cut Theorem]], [[Hopcroft-Karp]], [[Stable Marriage]] → [[Set - Flow and Matching (worksheet style)]].
3. **Day 3, pre-midsem (Section A):** [[Master Theorem]] table, [[Median of Medians]], [[Quicksort Partition]], [[Asymptotic Notation]], DP tables, [[Huffman Codes]].
4. **Night before:** [[Complexity Cheat Sheet]] + [[2-Mark Questions]] + [[NP-Completeness]].

> [!question] Which topics are "post-midsem"?
> The syllabus doesn't say. Usually the midsem covers Ch 1–4, 7, 9, 12 (maybe DP), and post-midsem is greedy + graphs (Ch 15, 20–25). Check your midsem paper. If DP was after midsem, add MCM/LCS/OBST to Section B practice.

## How to use this vault in Obsidian
- Open the `notes` folder as a vault (*Open folder as vault*).
- Every `[[link]]` jumps to the detailed page. Aliases mean `[[BFS]]`, `[[MST]]`, `[[Dijkstra]]`, `[[LCS]]`, `[[OBST]]` etc. all resolve.
- `> [!question]-` callouts are folded. Click to reveal the answer.
- Use **Graph view** to see how the topics connect, and the `#high-yield` tag to filter the ⭐ notes.
