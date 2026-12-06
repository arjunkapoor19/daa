---
aliases: [RANDOMIZED-SELECT, Quickselect, Selection in Expected Linear Time, Order Statistics, CLRS 9.2]
tags: [daa, ch9]
---
# Selection in Expected Linear Time (CLRS 9.2)
Back to [[00 Home]] · Worst-case version: [[Median of Medians]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Find the i-th smallest of n distinct numbers, for example the median, without sorting all of them.
>
> **Idea.** Partition around a random pivot, as quicksort does. The pivot lands in its sorted position, so you learn its rank k. If k equals i, the pivot is the answer. Otherwise the answer is on one side only, so recurse on that side and ignore the other. A random pivot usually removes a good share of the elements, so the sizes shrink geometrically and the expected total work is linear.

**Selection problem:** given $n$ distinct numbers and $i$ with $1\le i \le n$, find the **i-th order statistic** (the element larger than exactly $i-1$ others). Median: $i = \lfloor (n+1)/2\rfloor$ (lower median).

Sorting gives $O(n\lg n)$. We can do $\Theta(n)$.

## How it works, step by step
1. If the range has one element, return it.
2. Swap a random element of the range into the last position. Partition around it with [[Quicksort Partition|PARTITION]]. The pivot ends at position q.
3. Count k, the pivot's rank in the range. That is the number of elements on the low side, plus 1 for the pivot.
4. If i equals k, return the pivot.
5. If i is less than k, the answer is on the low side. Look for the i-th smallest element there.
6. If i is greater than k, the answer is on the high side. The low side and the pivot are k elements smaller than it, so look for the (i - k)-th smallest element on the high side.

## Pseudocode

```
RANDOMIZED-SELECT(A, p, r, i)
  if p == r
      return A[p]              // 1 <= i <= r-p+1 when p == r means i = 1
  q = RANDOMIZED-PARTITION(A, p, r)
  k = q - p + 1                // number of elements in low side + pivot
  if i == k
      return A[q]              // the pivot is the answer
  elseif i < k
      return RANDOMIZED-SELECT(A, p, q-1, i)
  else
      return RANDOMIZED-SELECT(A, q+1, r, i-k)
```
RANDOMIZED-PARTITION swaps a uniformly random element into $A[r]$, then calls [[Quicksort Partition|PARTITION]].

**Difference from quicksort:** it recurses on **only one side**.

**Reading the pseudocode**
- `A[p..r]` is the part of the array still being searched. `i` is the rank wanted inside that part, not inside the whole array. To search the whole array, call `RANDOMIZED-SELECT(A, 1, n, i)`.
- When `p == r`, one element is left, so it must be the answer.
- `q` is the position where the pivot ends after partitioning.
- `k = q - p + 1` is the pivot's rank inside `A[p..r]`.
- The last call passes `i-k` because it drops k smaller elements, the low side and the pivot.

## Running time
| | Time | Why |
|---|---|---|
| Worst | $\Theta(n^2)$ | always unlucky: partition around the max or min, $T(n)=T(n-1)+\Theta(n)$ |
| Expected | $\Theta(n)$ | see below |

> [!tip] The expected-time argument in plain words
> Imagine the current elements in sorted order. If the pivot falls in the middle half, each side has at most about 3/4 of the elements, so the side you keep has at most about 3/4 of them. Half of the elements sit in the middle half, so a random pivot lands there at least half the time. That is like flipping a fair coin until it shows heads, which takes 2 flips on average. So on average, it takes at most 2 partitions to cut the size to 3/4 or less. Each partition costs time proportional to the current size. The total is a constant times $n + \tfrac34 n + (\tfrac34)^2 n + \dots$, a geometric series that sums to 4n.

**Expected-time intuition (4e argument):** call a partition *helpful* if it leaves at most $3/4$ of the elements. A random pivot lands in the middle half with probability ≥ 1/2, so on average it takes at most 2 partitions to get a helpful one. Each "generation" works on at most $(3/4)^k n$ elements, so total expected work ≤ $\sum_k 2c(3/4)^k n = 8cn = O(n)$.

(3e-style proof: $E[T(n)] \le \frac{2}{n}\sum_{k=\lfloor n/2\rfloor}^{n-1}E[T(k)] + O(n)$, then substitute $E[T(n)]\le cn$.)

## 2-mark questions
> [!question]- Why is RANDOMIZED-SELECT faster than quicksort?
> It recurses into only one of the two partitions. Expected cost is a geometric series $n + \tfrac34n + \dots = O(n)$ rather than $n\lg n$.

> [!question]- Worst case of RANDOMIZED-SELECT and when it happens?
> $\Theta(n^2)$, when every random pivot is the largest (or smallest) remaining element.

> [!question]- What is k in the algorithm?
> $k=q-p+1$, the rank of the pivot within $A[p..r]$. If $i=k$ the pivot is the answer. If $i>k$ we look for the $(i-k)$-th smallest on the high side.
