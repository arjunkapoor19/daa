---
aliases: [Activity-Selection Problem, Interval Scheduling, GREEDY-ACTIVITY-SELECTOR, CLRS 15.1]
tags: [daa, ch15]
---
# Activity-Selection Problem (CLRS 15.1)
Back to [[00 Home]] · Technique: [[Greedy Algorithms]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** You have one room and a list of activities that want to use it. Activity i starts at time $s_i$ and finishes at time $f_i$. Two activities that overlap can't both get the room. Choose as many activities as possible.
>
> **Idea.** Take the activity that finishes first. Then repeat with the activities that start at or after the time it finishes. Finishing first leaves the most time free for the rest. You can swap the earliest finisher into any best schedule without causing a clash, so taking it never costs you an activity.

**Problem:** activities $a_1..a_n$, each with $[s_i, f_i)$ (half-open). Two activities are **compatible** if their intervals don't overlap ($s_i\ge f_j$ or $s_j\ge f_i$). Find a **maximum-size** set of mutually compatible activities.

## Greedy choice: pick the activity that finishes earliest
> [!tip] Theorem 15.1 in plain words
> $S_k$ is the set of activities that start at or after the time activity $a_k$ finishes. The theorem says the earliest finisher in that set, $a_m$, belongs to at least one best answer. The proof takes any best answer and its earliest finisher $a_j$. Every other activity in that answer starts at or after $a_j$ finishes. $a_m$ finishes no later than $a_j$, so those activities also start after $a_m$ finishes. Swapping $a_j$ out and $a_m$ in causes no clash and keeps the same size, so the new set is also a best answer.

> [!important] Theorem 15.1
> For any nonempty subproblem $S_k$, let $a_m$ be the activity with the **earliest finish time**. Then $a_m$ is in some maximum-size compatible subset of $S_k$.
>
> *Proof (exchange):* let $A_k$ be a max set and $a_j$ its earliest-finishing activity. If $a_j = a_m$, done. Otherwise $A'_k = A_k - \{a_j\}\cup\{a_m\}$. Since $f_m\le f_j$, $a_m$ doesn't conflict with the rest of $A_k$. $|A'_k| = |A_k|$, so it's also maximum. ∎

## How it works, step by step
1. Sort the activities by finish time, earliest first.
2. Take the first activity. Remember it as the last one you chose.
3. Go through the remaining activities in order. If an activity starts at or after the last chosen activity finishes, take it and make it the new last chosen activity. Otherwise skip it.
4. When you reach the end of the list, the activities you took are the answer.

You look at each activity once, so the loop takes linear time after the sort.

## Pseudocode
```
GREEDY-ACTIVITY-SELECTOR(s, f, n)    // activities sorted by finish time
  A = {a1}
  k = 1
  for m = 2 to n
      if s[m] >= f[k]                // compatible with last chosen
          A = A ∪ {am}
          k = m
  return A
```
**Reading the pseudocode**
- `s` and `f` are arrays of start and finish times. `s[m]` and `f[m]` belong to activity $a_m$. The activities must already be sorted so that `f[1]` is the earliest finish time and `f[n]` the latest.
- `A` is the set of chosen activities. It starts with $a_1$, the activity that finishes first.
- `k` is the index of the activity chosen most recently. Because the list is sorted, `f[k]` is the latest finish time among the chosen activities.
- `if s[m] >= f[k]` checks that $a_m$ starts at or after the last chosen activity finishes. If it does, $a_m$ clashes with nothing in A.
- `A = A ∪ {am}` adds $a_m$ to A. The symbol `∪` means union, see [[Notation]].

**$\Theta(n)$** if already sorted by finish time, **$\Theta(n\lg n)$** including the sort.

## DP formulation (for comparison)
> [!tip] The formula in plain words
> $S_{ij}$ is the set of activities that start at or after $a_i$ finishes and finish at or before $a_j$ starts. $c[i,j]$ is the size of the largest compatible set inside $S_{ij}$. The formula tries every activity $a_k$ in $S_{ij}$ as a member. Choosing $a_k$ splits the rest into the activities before $a_k$ and the activities after it, and each side is solved the same way. The +1 counts $a_k$ itself. The greedy rule skips this search, because Theorem 15.1 already tells it which activity to pick.

$c[i,j] = \max_{a_k\in S_{ij}}\{c[i,k]+c[k,j]+1\}$. This works but is overkill. Greedy is the point of the section.

## Worked example
| i | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $s_i$ | 1 | 3 | 0 | 5 | 3 | 5 | 6 | 8 | 8 | 2 | 12 |
| $f_i$ | 4 | 5 | 6 | 7 | 9 | 9 | 10 | 11 | 12 | 14 | 16 |

Pick $a_1$ (f=4) → $a_4$ (s=5≥4, f=7) → $a_8$ (s=8≥7, f=11) → $a_{11}$ (s=12≥11). **Answer: {a1, a4, a8, a11}, size 4.** ({a2, a4, a9, a11} is also maximum.)

## Greedy rules that FAIL (good 2-mark counterexamples)
| Rule | Counterexample |
|---|---|
| Shortest duration first | [1,5), [4,7), [6,10): picks [4,7), which blocks both others → 1 instead of 2 |
| Earliest start first | [0,10), [1,2), [3,4): picks [0,10) → 1 instead of 2 |
| Fewest conflicts first | possible to construct one that fails (CLRS exercise 15.1-3) |
| **Latest start first** | ✅ works (symmetric to earliest finish) |

## 2-mark questions
> [!question]- Why choose the earliest finish time?
> It leaves the most room for the remaining activities. The exchange argument shows some optimal solution always contains it.

> [!question]- Running time of the greedy activity selector?
> $\Theta(n)$ after sorting, $O(n\lg n)$ overall.

> [!question]- Does "shortest activity first" work? Give a counterexample.
> No. [1,5), [4,7), [6,10): shortest is [4,7), which conflicts with both others. Optimal is {[1,5), [6,10)}.
