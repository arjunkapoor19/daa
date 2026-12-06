---
aliases: [Quicksort, PARTITION, Lomuto Partition, Partition, CLRS 7.1]
tags: [daa, ch7]
---
# Quicksort and PARTITION (CLRS 7.1)
Back to [[00 Home]] · Uses [[Divide and Conquer]] · Partition is reused in [[Randomized Select]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Sort an array in place, without a second array.
>
> **Idea.** Pick one element as the pivot. Rearrange the array so that elements no bigger than the pivot come before it and larger elements come after it. The pivot is now in its final sorted position. Sort the part before it and the part after it the same way. No combine step is needed, because every element of the first part is already no bigger than every element of the second.

## How it works, step by step
1. If the range $A[p..r]$ has fewer than 2 elements, stop. It is already sorted.
2. Take the last element, $A[r]$, as the pivot x.
3. Scan the other elements from left to right. Keep a "low side" at the front of the range for elements no bigger than x. It starts empty.
4. When the scan finds an element no bigger than x, grow the low side by one position and swap the element into that position. When it finds an element bigger than x, leave it where it is.
5. After the scan, swap the pivot into the position just after the low side. Everything before the pivot is now no bigger than x, and everything after it is bigger.
6. Sort the part before the pivot and the part after it with the same steps.

## Divide and conquer view
- **Divide:** partition $A[p..r]$ into $A[p..q-1] \le A[q] \le A[q+1..r]$
- **Conquer:** sort the two sides recursively
- **Combine:** nothing to do (in place)

```
QUICKSORT(A, p, r)
  if p < r
      q = PARTITION(A, p, r)
      QUICKSORT(A, p, q-1)
      QUICKSORT(A, q+1, r)

PARTITION(A, p, r)          // Lomuto, pivot = last element
  x = A[r]
  i = p - 1
  for j = p to r - 1
      if A[j] <= x
          i = i + 1
          exchange A[i] with A[j]
  exchange A[i+1] with A[r]
  return i + 1
```
PARTITION runs in $\Theta(n)$ for $n = r-p+1$.

**Reading the pseudocode**
- `p` and `r` are the first and last positions of the range being sorted. To sort the whole array, call `QUICKSORT(A, 1, n)`.
- `q` is the pivot's final position, which PARTITION returns. The two recursive calls skip position q, because the pivot is already in place.
- `x = A[r]` makes the last element the pivot.
- `i` is the last position of the low side, the elements no bigger than x. It starts at `p - 1`, so the low side starts empty.
- `j` visits every position except the pivot's.
- When `A[j] <= x`, the code adds one position to the low side and swaps A[j] into it. The element it swaps out was bigger than x, so it stays on the high side. If the high side is still empty, the swap exchanges A[j] with itself.
- The last `exchange` moves the pivot to position i + 1, between the two sides. `return i + 1` hands back that position.

## Loop invariant (asked very often)
> [!tip] The invariant in plain words
> While the loop runs, the range splits into four regions, left to right. Positions p to i hold elements no bigger than x. Positions i + 1 to $j-1$ hold elements bigger than x. Positions j to $r-1$ are not checked yet. Position r holds the pivot. Each pass of the loop takes the first unchecked element and puts it in the correct region. When the loop ends, no unchecked elements remain, so one swap of the pivot finishes the job.

At the start of each iteration of the for loop, for any index k:
1. If $p \le k \le i$, then $A[k] \le x$ (the low side)
2. If $i+1 \le k \le j-1$, then $A[k] > x$ (the high side)
3. If $k = r$, then $A[k] = x$ (the pivot)

(Elements in $A[j..r-1]$ are not yet examined.)
- **Initialization:** $i=p-1$, $j=p$, so both regions are empty.
- **Maintenance:** if $A[j]>x$, just increment $j$. If $A[j]\le x$, increment $i$, swap, then increment $j$.
- **Termination:** $j=r$, so every element is in one of the three sets. The final swap puts the pivot between the two sides.

## Worked trace: A = ⟨2, 8, 7, 1, 3, 5, 6, 4⟩, pivot x = 4
| j | A[j] | action | array after | i |
|---|---|---|---|---|
| 1 | 2 | ≤4: i=1, swap A1,A1 | 2 8 7 1 3 5 6 4 | 1 |
| 2 | 8 | >4 | 2 8 7 1 3 5 6 4 | 1 |
| 3 | 7 | >4 | 2 8 7 1 3 5 6 4 | 1 |
| 4 | 1 | ≤4: i=2, swap A2,A4 | 2 1 7 8 3 5 6 4 | 2 |
| 5 | 3 | ≤4: i=3, swap A3,A5 | 2 1 3 8 7 5 6 4 | 3 |
| 6 | 5 | >4 | 2 1 3 8 7 5 6 4 | 3 |
| 7 | 6 | >4 | 2 1 3 8 7 5 6 4 | 3 |
| end | | swap A4 and A8 | **2 1 3 4 7 5 6 8** | return **4** |

## Performance (7.2, for context)
> [!tip] Why the split decides the running time
> At each level of the recursion, the PARTITION calls together examine at most n elements, so a level costs at most about n. What changes is the number of levels. A balanced split halves the size each time, so there are about lg n levels and the total is about n lg n. The worst split peels off only the pivot, so there are about n levels and the total is about n². Any fixed proportion, even 9 to 1, gives $\log_{10/9} n$ levels on the longest path. That is a constant times lg n (about 6.6 lg n), so the total stays $\Theta(n\lg n)$.

| Case | Split | Recurrence | Time |
|---|---|---|---|
| Worst | $n-1 : 0$ (already sorted input, or all elements equal) | $T(n)=T(n-1)+\Theta(n)$ | $\Theta(n^2)$ |
| Best | balanced | $T(n)=2T(n/2)+\Theta(n)$ | $\Theta(n\lg n)$ |
| Any constant split, e.g. 9:1 | | $T(9n/10)+T(n/10)+cn$ | $\Theta(n\lg n)$ |
| Randomized (expected) | | | $\Theta(n\lg n)$ |

## 2-mark questions
> [!question]- What does PARTITION return when all elements are equal? What's quicksort's time then?
> Every $A[j]\le x$, so $i$ ends at $r-1$ and it returns $r$. The split is $n-1:0$, so $\Theta(n^2)$.

> [!question]- What is quicksort's running time on an already-sorted array?
> $\Theta(n^2)$. The pivot (the last element) is the max, so every split is $n-1 : 0$.

> [!question]- Is quicksort stable? In place?
> Not stable. In place (only $O(\lg n)$ to $O(n)$ stack space).

> [!question]- State the loop invariant of PARTITION.
> $A[p..i]\le x$, $A[i+1..j-1]>x$, $A[r]=x$.
