---
aliases: [Algorithm, CLRS 1.1, Problem Instance, Correct Algorithm]
tags: [daa, ch1]
---
# Algorithms Basics (CLRS 1.1)
Back to [[00 Home]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Before you study any algorithm, you need exact words for what an algorithm is and when it counts as correct. Every later chapter uses these words.
>
> **Idea.** A problem says which outputs count as correct for each possible input. Some inputs have more than one correct output. An instance is one actual input. An algorithm is a sequence of well-defined steps that turns an input into an output in finite time. It is correct only if it stops with the right output on every instance, not just on most of them.

**Algorithm:** a well-defined computational procedure that takes some value(s) as **input** and produces value(s) as **output** in a finite amount of time. It is a tool for solving a well-specified **computational problem**.

## Key terms
| Term | Meaning |
|---|---|
| Computational problem | Specifies the desired input/output relationship for all problem instances (e.g. sorting: input $\langle a_1..a_n\rangle$, output a permutation with $a'_1 \le \dots \le a'_n$). |
| Instance | One specific input (e.g. ⟨31, 41, 59, 26⟩). |
| Correct algorithm | **Halts** on every input instance with the correct output. It *solves* the problem. |
| Incorrect algorithm | May not halt on some inputs, or may halt with a wrong answer. These can still be useful if the error rate is controlled. |
| Data structure | A way to store and organise data to make access and modification efficient. |

## Why study efficiency
> [!tip] The sorting comparison in plain words
> $c_1$ and $c_2$ are constants that depend on the machine and on how well the code is written. $\lg n$ is the base-2 logarithm, see [[Notation]]. Insertion sort's time grows like n times n. Merge sort's time grows like n times $\lg n$, and $\lg n$ is far smaller than n when n is large. A faster machine only changes the constant. So once n is large enough, the gap between n and $\lg n$ outgrows any constant, and merge sort finishes first.

- Even with infinitely fast computers you'd want to know the algorithm is **correct** and halts.
- Different algorithms for the same problem differ wildly: insertion sort $c_1 n^2$ vs merge sort $c_2 n\lg n$. For big $n$, merge sort wins even on a much slower machine.
- **Hard problems:** no efficient algorithm is known for NP-complete problems → see [[NP-Completeness]].

## Example problems (CLRS lists)
Human Genome (uses [[Dynamic Programming]], e.g. [[Longest Common Subsequence]]), Internet routing (shortest paths, [[Dijkstra's Algorithm]]), e-commerce crypto, resource allocation (linear programming), etc.

## 2-mark questions
> [!question]- What makes an algorithm *correct*?
> For **every** input instance it halts and outputs the correct answer.

> [!question]- Difference between a problem and an instance?
> A problem is the general input→output specification; an instance is one concrete input that satisfies the problem's constraints.

> [!question]- Give two characteristics every algorithm must have.
> Finite time (terminates), well-defined steps, takes input, produces output, effectiveness.

Related: [[Asymptotic Notation]]
