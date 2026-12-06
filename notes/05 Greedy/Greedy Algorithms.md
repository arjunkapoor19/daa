---
aliases: [Greedy, Greedy Method, Greedy-Choice Property, Elements of Greedy Strategy, CLRS 15.2]
tags: [daa, ch15]
---
# Elements of the Greedy Strategy (CLRS 15.2)
Back to [[00 Home]] · Compare: [[Dynamic Programming]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Many optimization problems ask for the best set of choices, such as the largest set of non-overlapping activities or the shortest encoding of a file. Trying every combination of choices is too slow.
>
> **Idea.** A greedy algorithm makes the choice that looks best right now, keeps it, and moves on to the one smaller problem that is left. It never goes back to change a choice. This gives a best answer only when two things are true. First, the greedy choice is part of some best answer. Second, a best answer to what is left, plus that choice, is a best answer overall. When the first fails, use [[Dynamic Programming]], which compares all the choices before it commits.

> [!tip] The two properties in plain words
> **Greedy-choice property.** Taking the choice that looks best now never rules out a best answer. You prove it with an exchange argument. Start from any best answer. Swap the greedy choice into it. Show that the result is still allowed and no worse. Then some best answer contains the greedy choice.
>
> **Optimal substructure.** After you make the greedy choice, what is left is a smaller problem of the same kind. A best answer to that smaller problem, plus your choice, is a best answer to the whole problem. DP needs this property too.

A greedy algorithm makes the choice that looks best **right now** and never revisits it. It doesn't always give an optimum. It works when the problem has:

| Property | Meaning |
|---|---|
| **Greedy-choice property** | A globally optimal solution can be reached by making a locally optimal (greedy) choice. Prove it with an **exchange argument**: take any optimal solution and swap in the greedy choice without making it worse. |
| **Optimal substructure** | After the greedy choice, an optimal solution to the remaining subproblem, combined with the choice, is optimal overall. |

## Design steps
1. Cast the problem as: make a choice, leaving **one** subproblem.
2. Prove there is always an optimal solution containing the greedy choice (the choice is safe).
3. Show greedy choice + optimal sub-solution = optimal solution.

## Greedy vs DP
| | Greedy | DP |
|---|---|---|
| Choice made | before solving subproblems | after solving subproblems |
| Direction | top-down | usually bottom-up |
| Subproblems left | one | many |
| Example | [[Fractional vs 0-1 Knapsack|fractional knapsack]], [[Activity Selection]], [[Huffman Codes]], [[Kruskal's Algorithm]], [[Prim's Algorithm]], [[Dijkstra's Algorithm]] | 0-1 knapsack, [[Longest Common Subsequence|LCS]], [[Matrix Chain Multiplication|MCM]] |

The classic example of greedy failing is [[Fractional vs 0-1 Knapsack]].

## 2-mark questions
> [!question]- Name the two properties a problem must have for greedy to work.
> The greedy-choice property and optimal substructure.

> [!question]- How do you prove the greedy-choice property?
> Exchange argument: take an arbitrary optimal solution, swap in the greedy choice, and show the result is still feasible and no worse.

> [!question]- Give a problem with optimal substructure where greedy fails.
> 0-1 knapsack, or coin change with denominations {1, 3, 4} for amount 6 (greedy gives 4+1+1, three coins; optimal is 3+3, two coins).
