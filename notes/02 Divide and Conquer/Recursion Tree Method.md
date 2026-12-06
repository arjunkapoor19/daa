---
aliases: [Recursion Tree, Recursion-Tree, CLRS 4.4]
tags: [daa, ch4]
---
# Recursion-Tree Method (CLRS 4.4)
Back to [[00 Home]] · Part of [[Divide and Conquer]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Find out what a recurrence solves to, usually as a guess that you then prove with the [[Substitution Method]].
>
> **Idea.** Draw each recursive call as a node. In the node, write the work that call does outside its own recursive calls. Add up each level of the tree, then add up the levels. The level sums often follow a pattern, such as shrinking by the same factor at each level. The pattern tells you whether the root, the leaves, or all levels together set the total.

Draw the tree of recursive calls. Each node holds the cost of **one** subproblem (excluding its recursive calls). **Sum each level**, then sum the levels. It is mainly used to produce a guess for the [[Substitution Method]], but a careful tree can be a proof by itself.

## Template for $T(n) = aT(n/b)+f(n)$
> [!tip] The template in plain words
> The root is at depth 0. Each level down multiplies the number of calls by a, so depth i has $a^i$ calls. Each level down also divides the input size by b, so each call at depth i has input size $n/b^i$ and does $f(n/b^i)$ work. The input shrinks to a constant after $\log_b n$ divisions, so that is the height. The bottom level has $a^{\log_b n}$ leaves, which equals $n^{\log_b a}$, and each leaf costs a constant.

- Depth $i$ has $a^i$ nodes, each of size $n/b^i$, so the level costs $a^i f(n/b^i)$.
- Height $= \log_b n$.
- Leaves: $a^{\log_b n} = n^{\log_b a}$, so the leaf level costs $\Theta(n^{\log_b a})$.
$$T(n) = \Theta(n^{\log_b a}) + \sum_{j=0}^{\log_b n - 1} a^j f(n/b^j)$$

## Example 1: $T(n) = 3T(n/4) + cn^2$
- Level $i$: $3^i$ nodes × $c(n/4^i)^2$ = $(3/16)^i cn^2$
- Decreasing geometric series: $\sum (3/16)^i cn^2 \le \frac{1}{1-3/16}cn^2 = \frac{16}{13}cn^2$
- Leaves: $n^{\log_4 3} = o(n^2)$
- **$T(n) = \Theta(n^2)$** (the root dominates)

## Example 2 (unequal split): $T(n) = T(n/3) + T(2n/3) + cn$
> [!tip] Unequal splits in plain words
> The two children of a node get one third and two thirds of its input. Their sizes add up to the parent's size, so every full level costs cn in total. The path that always takes the one-third piece reaches a leaf first, after $\log_3 n$ levels. The path that always takes the two-thirds piece is the longest, at $\log_{3/2} n$ levels. Below depth $\log_3 n$ some nodes are missing, so those levels cost at most cn. That gives at most cn per level times $\log_{3/2} n$ levels for the upper bound. The full levels give the lower bound. Both bounds are $\Theta(n\lg n)$, because logs to different constant bases differ by only a constant factor.

- Each full level sums to $cn$.
- Shortest path to a leaf has length $\log_3 n$, longest has length $\log_{3/2} n$.
- So $T(n) = O(n\log_{3/2} n) = O(n\lg n)$, and $\Omega(n \log_3 n)$ from the full levels.
- **$T(n)=\Theta(n\lg n)$**. (The master theorem can't handle this.)

## Example 3: $T(n) = 2T(n/2)+n^2$
Levels: $n^2, n^2/2, n^2/4,\dots$ This is decreasing geometric, so $\Theta(n^2)$.

## Example 4: $T(n) = 4T(n/2) + n$
Levels: $n, 2n, 4n, \dots$ This is increasing geometric, so the leaves dominate: $\Theta(n^{\lg 4}) = \Theta(n^2)$.

> [!tip] Three shapes of tree, which are the three [[Master Theorem]] cases
> - Level costs **increase** geometrically → leaves dominate → case 1
> - Level costs are **about equal** → (#levels) × (level cost) → case 2
> - Level costs **decrease** geometrically → root dominates → case 3

## 2-mark questions
> [!question]- Use a recursion tree for $T(n) = T(n/2)+T(n/4)+n$.
> Level sums: $n, \tfrac34 n, (\tfrac34)^2 n, \dots$ This is decreasing geometric, so $\Theta(n)$.

> [!question]- What is the number of leaves in the recursion tree of $T(n)=aT(n/b)+f(n)$?
> $a^{\log_b n} = n^{\log_b a}$.
