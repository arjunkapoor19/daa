---
aliases: [LCS, LCS-LENGTH, Subsequence, CLRS 14.4]
tags: [daa, ch14, high-yield]
---
# Longest Common Subsequence (CLRS 14.4)
Back to [[00 Home]] · Technique: [[Dynamic Programming]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Given two sequences X and Y, find a longest sequence that appears in both in the same order. Its elements do not have to sit next to each other.
>
> **Idea.** Look at the last element of each sequence. If they match, every LCS ends with that element, and the rest of it is an LCS of the two sequences without their last elements. If they differ, at least one of the two last elements is not in the LCS. So drop one or the other, solve both smaller problems, and keep the longer answer. Every subproblem is a pair of prefixes, the first i elements of X and the first j elements of Y. There are only $(m+1)(n+1)$ such pairs, where m and n are the lengths of X and Y, so a table holds them all.

A **subsequence** keeps order but not contiguity: ⟨B, C, D, B⟩ is a subsequence of ⟨A, B, C, B, D, A, B⟩.
**LCS problem:** given $X=\langle x_1..x_m\rangle$ and $Y=\langle y_1..y_n\rangle$, find a longest common subsequence.

Brute force: $2^m$ subsequences of X, so exponential.

## Theorem 14.1 (optimal substructure)
> [!tip] Theorem 14.1 in plain words
> $X_i$ means the first i elements of X, and $Y_j$ means the first j elements of Y. Z is one LCS of the full sequences, and k is its length.
> - Case 1. The last elements match. Then Z ends with that element, and the rest of Z is an LCS of both sequences without their last elements.
> - Cases 2 and 3. The last elements differ, so Z cannot end with both of them. If Z does not end with $x_m$, deleting $x_m$ from X loses nothing. If Z does not end with $y_n$, deleting $y_n$ from Y loses nothing.

Let $Z = \langle z_1..z_k\rangle$ be any LCS of $X_m$ and $Y_n$.
1. If $x_m = y_n$: $z_k = x_m = y_n$ and $Z_{k-1}$ is an LCS of $X_{m-1}, Y_{n-1}$.
2. If $x_m\ne y_n$ and $z_k\ne x_m$: Z is an LCS of $X_{m-1}, Y$.
3. If $x_m \ne y_n$ and $z_k\ne y_n$: Z is an LCS of $X, Y_{n-1}$.

## Recurrence
> [!tip] What each cell means
> $c[i,j]$ is the length of an LCS of the first i elements of X and the first j elements of Y. Row 0 and column 0 hold 0, because one of the two sequences is empty.
> - If $x_i = y_j$, the matching pair adds 1 to the best answer without both of them. That answer is in the cell diagonally up and to the left, $c[i-1,j-1]$.
> - If $x_i \ne y_j$, at least one of them is not used. Dropping $x_i$ gives the cell above, $c[i-1,j]$. Dropping $y_j$ gives the cell to the left, $c[i,j-1]$. You do not know which one to drop, so you try both and take the max, because you want the longest subsequence.
>
> The arrow in `b[i,j]` records which cell the value came from. To read off the LCS, start at the bottom-right cell and follow the arrows back. Each ↖ marks an element of the LCS.

$$c[i,j]=\begin{cases}0 & i=0 \text{ or } j=0\\ c[i-1,j-1]+1 & i,j>0,\ x_i=y_j\\ \max(c[i,j-1],\,c[i-1,j]) & i,j>0,\ x_i\ne y_j\end{cases}$$
The table b[i,j] stores arrows: ↖ (match), ↑ (from $c[i-1,j]$), ← (from $c[i,j-1]$). CLRS breaks ties toward **↑**.

**Time $\Theta(mn)$, space $\Theta(mn)$.** PRINT-LCS takes $O(m+n)$. You can drop the b table and rebuild from c in $O(m+n)$. For the length only, keep 2 rows: $O(\min(m,n))$ space.

## Worked example (CLRS): X = ABCBDAB, Y = BDCABA
> [!tip] How to read the table
> The rows follow X, top to bottom. The columns follow Y, left to right. Each cell shows $c[i,j]$ and its arrow. The bottom-right cell holds 4, the LCS length. To get the LCS itself, start there and follow the arrows. At each ↖, write down that row's letter. You collect the letters from last to first, so reverse them at the end.

| | | B | D | C | A | B | A |
|---|---|---|---|---|---|---|---|
| | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **A** | 0 | 0↑ | 0↑ | 0↑ | 1↖ | 1← | 1↖ |
| **B** | 0 | 1↖ | 1← | 1← | 1↑ | 2↖ | 2← |
| **C** | 0 | 1↑ | 1↑ | 2↖ | 2← | 2↑ | 2↑ |
| **B** | 0 | 1↖ | 1↑ | 2↑ | 2↑ | 3↖ | 3← |
| **D** | 0 | 1↑ | 2↖ | 2↑ | 2↑ | 3↑ | 3↑ |
| **A** | 0 | 1↑ | 2↑ | 2↑ | 3↖ | 3↑ | 4↖ |
| **B** | 0 | 1↖ | 2↑ | 2↑ | 3↑ | 4↖ | 4↑ |

**Length 4**, traceback gives **BCBA**. (BDAB and BCAB are also LCSs of length 4.)

## Practice: X = ACGTAB, Y = GTXAYB
Final table row for B: [0, 1, 2, 2, 3, 3, 4]. **LCS = GTAB, length 4.**

## 2-mark questions
> [!question]- Time complexity of LCS-LENGTH and why?
> $\Theta(mn)$: $(m+1)(n+1)$ table entries, each computed in $O(1)$.

> [!question]- Is the LCS unique?
> No, only its length is unique. E.g. BCBA, BDAB and BCAB for the CLRS example.

> [!question]- Find the LCS of "ABCD" and "ACBAD".
> Length 3, e.g. ABD or ACD.

> [!question]- Can you compute the LCS length in O(n) space?
> Yes. Keep only the previous row (2 rows of length $\min(m,n)+1$). But you can't reconstruct the LCS itself that way without extra work.
