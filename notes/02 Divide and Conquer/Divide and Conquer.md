---
aliases: [D&C, Divide-and-Conquer, Recurrence, Recurrences, CLRS 4]
tags: [daa, ch4]
---
# Divide and Conquer (CLRS Ch 4 overview)
Back to [[00 Home]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** You need a general way to design algorithms for large inputs, and a way to write down how long those algorithms take.
>
> **Idea.** Split the problem into smaller copies of itself. Solve each copy the same way, then join their answers. Once a piece is small enough, solve it directly. The time on an input of size n then depends on the time on smaller inputs. You write that as an equation that refers to itself, called a recurrence. Solving the recurrence gives the running time.
>
> **Picture it.** To sort a pile of exam papers, split the pile in half. Two friends each sort one half the same way. Then you merge the two sorted piles into one. That is merge sort.

Three steps:
1. **Divide** the problem into one or more smaller subproblems of the same kind.
2. **Conquer** them recursively. The **base case** is solved directly.
3. **Combine** the sub-solutions.

> [!tip] Reading a recurrence in plain words
> T(n) is the running time on an input of size n. In merge sort's recurrence below, $2T(n/2)$ is the time for the two recursive calls, each on half the input. $\Theta(n)$ is the time spent outside those calls, here mostly the merge. The base case says that below some fixed size $n_0$, the time is a constant, $\Theta(1)$.

The running time is written as a **recurrence**, e.g. merge sort: $T(n) = 2T(n/2) + \Theta(n)$.

**Algorithmic recurrence:** for $n < n_0$, $T(n)=\Theta(1)$. Floors and ceilings usually don't change the asymptotic answer, so CLRS drops them.

## Ways to solve recurrences
| Method | When to use | Note |
|---|---|---|
| [[Substitution Method]] | Guess, then prove by induction | Most rigorous. Needed when the master theorem doesn't apply. |
| [[Recursion Tree Method]] | To generate a guess | Sum the cost of each level |
| [[Master Theorem]] | $T(n) = aT(n/b)+f(n)$ | Fastest. Check which case applies. |
| Akra–Bazzi | Unequal splits, e.g. $T(n/3)+T(2n/3)$ | Mentioned in 4.7 (not in syllabus) |

## Chapter 4 examples
- [[Matrix Multiplication]] (simple recursive): $T(n) = 8T(n/2)+\Theta(1) = \Theta(n^3)$
- [[Strassen's Algorithm]]: $T(n) = 7T(n/2)+\Theta(n^2) = \Theta(n^{\lg 7}) \approx \Theta(n^{2.81})$
- Merge sort: $\Theta(n \lg n)$; binary search: $T(n)=T(n/2)+\Theta(1)=\Theta(\lg n)$

Also D&C: [[Quicksort Partition]], [[Randomized Select]], [[Median of Medians]].
