---
aliases: [DP, Optimal Substructure, Overlapping Subproblems, Memoization, CLRS 14]
tags: [daa, ch14]
---
# Dynamic Programming (CLRS Ch 14 overview)
Back to [[00 Home]] · Compare: [[Greedy Algorithms]] · [[Divide and Conquer]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Some optimisation problems have a natural recursive solution that solves the same smaller problems again and again. That repeated work can take exponential time.
>
> **Idea.** Solve each distinct subproblem once, store its answer in a table, and look the answer up whenever you need it again. Build each answer from the stored answers to smaller subproblems. This works when two things hold. First, **optimal substructure**: a best solution is made of best solutions to its subproblems. Second, **overlapping subproblems**: the recursion keeps meeting the same few subproblems, usually polynomially many, instead of always making new ones.

DP solves optimisation problems by combining solutions to subproblems that **overlap**. Each subproblem is solved once and its answer is stored in a table.

## Four steps (CLRS)
1. Characterise the structure of an optimal solution.
2. Recursively define the value of an optimal solution (the **recurrence**).
3. Compute the value, usually **bottom-up**.
4. Construct an optimal solution from the stored information (e.g. the `s` or `b` table).

## The two ingredients (14.3)
> [!tip] Cut-and-paste in plain words
> Suppose a best overall solution used a piece that is not the best answer to its own subproblem. Cut that piece out and paste in the better one. The overall solution improves, but it was already the best. That is impossible, so every piece of a best solution is a best solution itself.
>
> The paste only works if the new piece does not clash with the rest of the solution. Longest simple path fails here. A longer piece may reuse a vertex that the rest of the path already visits, and then the path is no longer simple.

| Ingredient | Meaning |
|---|---|
| **Optimal substructure** | An optimal solution contains optimal solutions to its subproblems. Prove it with **cut-and-paste**: if a sub-solution weren't optimal, swap in a better one and get a better overall solution, a contradiction. |
| **Overlapping subproblems** | The recursive algorithm revisits the same subproblems, so the number of *distinct* subproblems is polynomial. |

D&C, by contrast, creates **fresh** (non-overlapping) subproblems.

**Counter-example to optimal substructure:** the *longest simple path* problem. Its subproblems are not independent (they share vertices). Shortest paths do have optimal substructure.

## Top-down memoization vs bottom-up
| | Memoized (top-down) | Bottom-up |
|---|---|---|
| Order | recursion, natural | must order subproblems by size |
| Overhead | recursion calls | loops, smaller constants |
| Solves | only the needed subproblems | all subproblems |

Running time ≈ (number of subproblems) × (choices per subproblem).

## Problems in syllabus
> [!tip] How to read this table
> Each cell of a DP table holds the best answer to one subproblem. The recurrence says how to fill a cell from cells for smaller subproblems. Try every choice and keep the best one: the min when you want the lowest cost, the max when you want the longest or most valuable result. The running time is the number of cells times the choices per cell.
> - Matrix-chain and optimal BST have about $n^2$ cells and try up to n choices per cell, so they take $n^3$ time. Here n is the number of matrices or keys.
> - LCS has $(m+1)(n+1)$ cells and makes a constant amount of work per cell, so it takes $mn$ time. Here m and n are the lengths of the two sequences.
> - Rod cutting has n + 1 values, $r_0$ to $r_n$, and tries up to n lengths for the first piece of each, so it takes $n^2$ time. Here n is the rod length.

| Problem | Subproblem | Recurrence | Time | Space |
|---|---|---|---|---|
| [[Matrix Chain Multiplication]] | $m[i,j]$ | $\min_{i\le k<j}(m[i,k]+m[k+1,j]+p_{i-1}p_kp_j)$ | $\Theta(n^3)$ | $\Theta(n^2)$ |
| [[Longest Common Subsequence]] | $c[i,j]$ | match: $c[i-1,j-1]+1$, else max | $\Theta(mn)$ | $\Theta(mn)$ |
| [[Optimal Binary Search Tree]] | $e[i,j]$ | $\min_{i\le r\le j}(e[i,r-1]+e[r+1,j]+w(i,j))$ | $\Theta(n^3)$ | $\Theta(n^2)$ |
| Rod cutting (14.1, context) | $r_n$ | $\max_{1\le i\le n}(p_i + r_{n-i})$ | $\Theta(n^2)$ | $\Theta(n)$ |

## 2-mark questions
> [!question]- What are the two key properties for applying DP?
> Optimal substructure and overlapping subproblems.

> [!question]- DP vs divide and conquer?
> Both split into subproblems. D&C subproblems are disjoint and solved independently. DP subproblems overlap, so their results are stored to avoid recomputation.

> [!question]- DP vs greedy?
> DP considers all choices and picks the best using solved subproblems (bottom-up). Greedy makes the locally best choice first and then solves one remaining subproblem (top-down). Greedy needs the greedy-choice property.

> [!question]- Why doesn't longest simple path have optimal substructure?
> Combining longest simple paths q→r and r→t may repeat vertices, so the result isn't simple. The subproblems are not independent.
