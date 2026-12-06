---
aliases: [SELECT, Worst-case Linear Selection, BFPRT, Median-of-Medians, CLRS 9.3]
tags: [daa, ch9, high-yield]
---
# Selection in Worst-Case Linear Time (CLRS 9.3)
Back to [[00 Home]] · Expected-time version: [[Randomized Select]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Find the i-th smallest of n elements in linear time, even in the worst case.
>
> **Idea.** Selection by partitioning is fast when the pivot splits the elements well. [[Randomized Select]] hopes for a good pivot. SELECT builds one. It puts the elements in groups of 5, takes the median of each group, and then finds the median of those medians with a recursive call. That pivot x always has at least about 3/10 of the elements on each side. So every round throws away at least about 3/10 of the elements, and the total work stays linear.

**Idea:** guarantee a good split by picking the pivot deterministically as the **median of the group medians**.

## SELECT(A, i), classic description
1. Divide the $n$ elements into $\lceil n/5\rceil$ groups of 5 (the last group may be smaller).
2. Find the median of each group by insertion sort (constant time per group), $\Theta(n)$ in total.
3. Recursively call SELECT to find the median $x$ of the $\lceil n/5\rceil$ medians: $T(\lceil n/5 \rceil)$.
4. Partition around $x$. Let $k$ = (number on low side) + 1.
5. If $i = k$ return $x$. Else recurse on the low side (i < k) or on the high side looking for $i-k$.

> [!note] CLRS 4e variant
> 4e first strips off elements (repeatedly removing the minimum) until $n$ is divisible by 5, so groups are exactly 5. Groups are columns $A[p+j], A[p+j+g], \dots$ where $g = n/5$, and it uses PARTITION-AROUND(x). The analysis is the same: at least half of the $g$ group medians are ≤ x, and each of those groups has 3 elements ≤ x. So at least $3g/2 = 3n/10$ elements are ≤ x, and by symmetry at least $3n/10$ are ≥ x. The recursion is on at most $7g/2 = 7n/10$ elements.

## Why the split is good (draw the grid!)
> [!tip] The counting argument in plain words
> Draw each group of 5 as a sorted column, with its median in the middle. Order the columns by their medians, so x is the median of the middle column.
>
> At least half of the columns have a median of x or more. Leave out two of them: x's own column and the short last column, which may not have 3 elements to give. Each remaining column has a median greater than x, and its two larger elements are greater still. That is 3 elements greater than x per column.
>
> About half of the n/5 columns, times 3 elements each, gives about 3n/10 elements greater than x. The "minus 6" pays for the two columns you left out. The same argument from the other side gives about 3n/10 elements less than x. So whichever side SELECT recurses on, it keeps at most about 7n/10 elements.

Arrange the groups as columns, sorted with medians in the middle row, and order the columns by their medians.
- At least half of the medians are ≥ x. Each of those groups (except possibly x's own and the last partial one) has **3** elements ≥ x.
- So the number of elements greater than x is $\ge 3\left(\left\lceil\tfrac12\lceil n/5\rceil\right\rceil - 2\right) \ge \frac{3n}{10} - 6$.
- Symmetrically for less than x. So the recursion in step 5 is on **at most $\frac{7n}{10}+6$** elements.

## Recurrence
> [!tip] The recurrence in plain words
> T(n) is the worst-case time on n elements. SELECT makes two recursive calls. The first finds the median of the $\lceil n/5\rceil$ group medians. The second searches one side of the partition, which has at most $7n/10+6$ elements. Everything else, forming groups, finding each group's median, and partitioning, takes linear time. The two calls together get about $1/5 + 7/10 = 9/10$ of the input. So each level of the recursion does about 9/10 of the work of the level above it. Those amounts form a shrinking geometric series, which adds up to a constant times n.

$$T(n) \le T(\lceil n/5\rceil) + T(7n/10+6) + O(n)$$
Since $\frac15 + \frac{7}{10} = \frac{9}{10} < 1$, the work shrinks geometrically, so **$T(n) = \Theta(n)$**.
(Substitution: guess $T(n)\le cn$, get $cn/5 + c + 7cn/10 + 6c + an = cn + (-cn/10 + 7c + an) \le cn$ when $n \ge 140$ and $c\ge 20a$.)

## Group size matters (classic exam question)
> [!tip] The test in plain words
> Add the two fractions in the recurrence: the share of the input that goes to the median-of-medians call, and the share that goes to the call on one side of the partition. If the sum is less than 1, each level of the recursion does less work than the one above, and the total is linear. If the sum is exactly 1, every level costs about n, there are about lg n levels, and the total is n lg n.

| Group size | Recurrence | Result |
|---|---|---|
| 3 | $T(n/3)+T(2n/3)+O(n)$ | $1/3+2/3 = 1$, so $\Theta(n\lg n)$ ❌ |
| 5 | $T(n/5)+T(7n/10)+O(n)$ | $9/10<1$, so $\Theta(n)$ ✅ |
| 7 | $T(n/7)+T(5n/7)+O(n)$ | $6/7<1$, so $\Theta(n)$ ✅ |

(For groups of 7: at least $4 \cdot \frac12 \cdot \frac{n}{7} = \frac{2n}{7}$ elements on each side, so recurse on ≤ $5n/7$.)

## 2-mark questions
> [!question]- Why does SELECT with groups of 3 not run in linear time?
> Recursion sizes are $n/3$ and $2n/3$, which add up to $n$. Every level of the recursion tree costs $cn$ and there are $\Theta(\lg n)$ levels, so $\Theta(n\lg n)$.

> [!question]- At least how many elements are greater than the median-of-medians x?
> $\ge 3n/10 - 6$ (about 30% of the elements).

> [!question]- Compare SELECT and RANDOMIZED-SELECT.
> Both $\Theta(n)$. SELECT is worst-case linear but has larger constants. RANDOMIZED-SELECT is expected linear, $\Theta(n^2)$ worst case, and faster in practice.

> [!question]- How can SELECT make quicksort worst-case $O(n\lg n)$?
> Use SELECT to find the median as the pivot. Every split is balanced: $T(n)=2T(n/2)+\Theta(n)$.
