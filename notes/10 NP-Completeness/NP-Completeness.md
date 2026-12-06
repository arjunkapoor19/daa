---
aliases: [NP, P, NPC, NP-Complete, NP-Hard, P vs NP, Class P, Class NP, Tractable, Intractable, CLRS 34 intro, CLRS 34.1]
tags: [daa, ch34]
---
# NP-Completeness (CLRS Ch 34 intro, the "first four pages")
Back to [[00 Home]] · Next: [[Polynomial-Time Reductions]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Some problems have fast algorithms. For many others, nobody has found one. This chapter gives you a way to show that a problem is as hard as a large family of problems that all seem to lack fast algorithms.
>
> **Idea.** Sort yes-or-no problems by how hard they are. Fast here means polynomial time, a running time of at most a constant power of the input size. P holds the problems you can solve in polynomial time. NP holds the problems where you can check a proposed yes answer, called a certificate, in polynomial time. The NP-complete problems are the hardest problems in NP, because every problem in NP reduces to each of them. So a fast algorithm for any one NP-complete problem would give a fast algorithm for every problem in NP. Nobody knows whether such an algorithm exists. That is the P versus NP question.

> [!info] Exam scope (prof's note)
> Only the **first four pages** of Ch 34 (the chapter introduction, before 34.1), plus whatever was covered in class. **Worth 2–3 marks**, so expect definitions, the "easy vs hard" pairs, and the decision/optimisation idea.

## Tractable vs intractable
- **Polynomial-time algorithm:** worst-case $O(n^k)$ for some constant k, where n is the input size.
- Problems solvable in polynomial time are **tractable** ("easy"). Problems that need superpolynomial time are **intractable** ("hard").
- Some problems can't be solved at all, e.g. Turing's **Halting Problem** (undecidable).
- Some can be solved, but not in $O(n^k)$ for any k.
- **NP-complete** problems: their status is **unknown**. No polynomial-time algorithm has been found, and no one has proved one can't exist.

## Similar-looking problems: one easy, one hard (classic 2-mark question)
| Easy (in P) | Hard (NP-complete) | Why they differ |
|---|---|---|
| **Shortest** simple paths: even with negative edges, $O(VE)$ ([[Bellman-Ford]]) | **Longest** simple path between two vertices (deciding whether a simple path with at least k edges exists) | Longest path has no optimal substructure ([[Dynamic Programming]]) |
| **Euler tour**: a cycle that uses each **edge** exactly once (vertices may repeat). $O(E)$: it exists iff the graph is connected and in-degree = out-degree at every vertex (directed) | **Hamiltonian cycle**: a simple cycle through each **vertex** exactly once | |
| **2-CNF satisfiability**: each clause has 2 literals, e.g. $(x_1\lor\lnot x_2)\land(\lnot x_1\lor x_3)\land(\lnot x_2\lor\lnot x_3)$ | **3-CNF satisfiability**: each clause has 3 literals | |

> [!tip] The classes in plain words
> P means you can find the answer fast. NP means that when the answer is yes, someone can hand you evidence for it, the certificate, and you can check that evidence fast. Every problem in P is in NP, because you can ignore the certificate and solve the problem. NP-hard means at least as hard as every problem in NP. NP-complete means NP-hard and also in NP. NP doesn't mean "not polynomial". It means "nondeterministic polynomial time".

## The classes
| Class | Definition | Intuition |
|---|---|---|
| **P** | solvable in polynomial time | easy to *solve* |
| **NP** | **verifiable** in polynomial time: given a **certificate** (a proposed solution), you can check it in time polynomial in the input size | easy to *check*. Example: for Hamiltonian cycle, the certificate is a list of vertices, and checking it is polynomial |
| **NPC** (NP-complete) | in NP, **and** as hard as any problem in NP | the hardest problems in NP |
| **NP-hard** | at least as hard as every problem in NP (every NP problem reduces to it). It **need not be in NP** | |

**NP** stands for "**nondeterministic polynomial** time", not "non-polynomial".

- **P ⊆ NP**: if you can solve it in polynomial time, you can verify it by solving it, ignoring the certificate.
- **Open question:** is P = NP? Most researchers believe **P ≠ NP**.
- **Key fact:** if **any** NP-complete problem can be solved in polynomial time, then **every** problem in NP can, so P = NP. If any NPC problem is not polynomial, none are.
- **Practical meaning:** if you prove your problem is NP-complete, stop looking for a fast exact algorithm. Use an **approximation** algorithm (Ch 35), a heuristic, or a tractable special case.

Picture, assuming P ≠ NP (NPC is the overlap of NP and NP-hard):
```
                 ┌──────────────── NP-hard ────────────┐
┌────────── NP ──┼──────────┐                          │
│   ┌─────┐      │   NPC    │   (e.g. halting problem, │
│   │  P  │      │          │    TSP optimisation)     │
│   └─────┘      │          │                          │
└────────────────┼──────────┘                          │
                 └─────────────────────────────────────┘
```

## How it works, step by step
To show that a problem X is NP-complete, follow these steps.
1. If X is an optimisation problem, turn it into a yes-or-no problem by adding a bound k.
2. Show that X is in NP. Describe a certificate and how to check it in polynomial time.
3. Pick a problem L that is already known to be NP-complete.
4. Give a polynomial-time reduction from L to X. It turns every instance of L into an instance of X with the same yes or no answer.
5. Step 4 shows that X is NP-hard. Together with step 2, X is NP-complete.

## Three key ideas in showing NP-completeness
### 1. Decision vs optimisation problems
- NP-completeness applies to **decision problems** (yes/no answers).
- An **optimisation** problem becomes a decision problem by adding a bound k. SHORTEST-PATH becomes PATH: "is there a path from u to v with **at most k** edges?"
- The decision problem is **no harder** than the optimisation one: solve the optimisation, then compare with k.
- So: if the decision version is hard, the optimisation version is hard too. If the optimisation version is easy, so is the decision version.

### 2. Reductions → [[Polynomial-Time Reductions]]
To show decision problem A is easy using B: transform any instance α of A into an instance β of B in polynomial time such that **α is yes ⟺ β is yes**. Then solve β.
- Use it the other way for hardness: if A is known to be hard (NPC) and **A reduces to B**, then B is hard.

### 3. A first NP-complete problem
Reductions need a starting hard problem. CLRS uses **circuit satisfiability** (34.3), proved directly NPC (Cook–Levin style). Then the chain is CIRCUIT-SAT → SAT → 3-CNF-SAT → CLIQUE → VERTEX-COVER, etc.

## If covered in class: 34.1 (polynomial time) and 34.5 (NPC problems)

> [!tip] Input size in plain words
> Running time is measured against the length of the input in bits. A number k written in binary takes about $\lg k$ bits. So an algorithm that takes about k steps is polynomial in k, but exponential in the length of the input. Such an algorithm is called pseudo-polynomial.

- **Abstract problem:** a relation between instances and solutions. A **decision problem** is a function from instances to {0, 1}.
- **Encoding:** map instances to binary strings. "Polynomial time" depends on the encoding: **unary vs binary matters**. E.g. an algorithm running in $\Theta(k)$ on integer k is polynomial in a unary input but **exponential** in a binary input (size $\lg k$). That's why 0-1 knapsack's $O(nW)$ is called **pseudo-polynomial**, and so is [[Ford-Fulkerson]]'s $O(E|f^*|)$.
- Formal-language view: P = {L : L is **decided** by a polynomial-time algorithm}.
- P is closed under union, intersection, concatenation, complement and Kleene star.
- **Known NPC problems (34.5):** CLIQUE, VERTEX-COVER, HAM-CYCLE, TSP (decision version), SUBSET-SUM, 3-CNF-SAT. Reduction chain: CIRCUIT-SAT → SAT → 3-CNF-SAT → {CLIQUE → VERTEX-COVER, SUBSET-SUM}, and 3-CNF-SAT → HAM-CYCLE → TSP.

## 2-mark questions
> [!question]- Define P, NP and NP-complete.
> P: decision problems solvable in polynomial time. NP: decision problems whose yes-instances have certificates verifiable in polynomial time. NPC: problems in NP to which every problem in NP reduces in polynomial time (in NP and NP-hard).

> [!question]- Difference between NP-hard and NP-complete?
> NP-complete = NP-hard **and** in NP. An NP-hard problem may lie outside NP (e.g. the halting problem, or optimisation versions of NPC problems).

> [!question]- Euler tour vs Hamiltonian cycle?
> Euler tour: every **edge** exactly once, polynomial ($O(E)$). Hamiltonian cycle: every **vertex** exactly once, NP-complete.

> [!question]- Why do we restrict NP-completeness to decision problems?
> It makes the theory simpler (formal languages), and it loses nothing: the decision version is no harder than the optimisation one, so hardness of the decision version implies hardness of the optimisation version.

> [!question]- If problem A ≤p B and B ∈ P, what can you say about A?
> A ∈ P.

> [!question]- If A is NP-complete and A ≤p B, what can you say about B?
> B is NP-hard. If also B ∈ NP, then B is NP-complete.

> [!question]- Give the decision version of the shortest-path problem.
> PATH = ⟨G, u, v, k⟩: does G contain a path from u to v with at most k edges?

> [!question]- Is P ⊆ NP? Why?
> Yes. A polynomial-time algorithm can verify by solving the problem itself and ignoring the certificate.

> [!question]- What does "NP" stand for?
> Nondeterministic polynomial time. Not "non-polynomial".
