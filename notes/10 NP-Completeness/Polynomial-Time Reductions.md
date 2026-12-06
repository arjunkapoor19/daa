---
aliases: [Reduction, Reductions, Reducibility, Polynomial Reduction, Karp Reduction, ≤p]
tags: [daa, ch34]
---
# Polynomial-Time Reductions (CLRS Ch 34 intro)
Back to [[00 Home]] · Context: [[NP-Completeness]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** You want to compare how hard two yes-or-no problems A and B are, without solving either one.
>
> **Idea.** Turn every instance of A into an instance of B, in polynomial time, so that the yes or no answer stays the same. Then any algorithm for B also solves A. You convert the input, run B's algorithm, and return its answer. So A is no harder than B, apart from the polynomial time the conversion takes. You write this as A ≤p B.

A **reduction algorithm** transforms any instance α of decision problem A into an instance β of decision problem B such that:
1. the transformation takes **polynomial time**, and
2. the answers agree: **α is yes ⟺ β is yes**.

We write **A ≤p B** ("A reduces to B"). Read it as "**A is no harder than B**".

```
  α (instance of A)  ──[poly-time reduction]──▶  β (instance of B)  ──[algorithm for B]──▶ yes/no
  └──────────────────────── a polynomial-time algorithm for A ──────────────────────────────────┘
```

## How it works, step by step
The diagram shows how a reduction turns an algorithm for B into an algorithm for A.
1. Take an instance α of A. An instance is one input to the problem.
2. Run the reduction to turn α into an instance β of B. This takes polynomial time.
3. Run the algorithm for B on β.
4. Return its answer as the answer for α. The reduction keeps yes as yes and no as no, so the answer is correct.

If B's algorithm runs in polynomial time, the whole procedure does too. β has polynomial size, because the reduction had only polynomial time to write it.

## Two directions (don't mix them up!)

> [!tip] Which way to reduce, in plain words
> A ≤p B means that a solver for B also solves A. If B is easy, A is easy. If A is hard, B must be hard too, or B's fast solver would make A easy. To prove that a new problem X is hard, put a known hard problem on the left of ≤p and X on the right.

| You know | You conclude |
|---|---|
| A ≤p B and **B ∈ P** | **A ∈ P** (use reductions to show a problem is easy) |
| A ≤p B and **A is NP-complete** | **B is NP-hard** (use reductions to show a problem is hard) |

> [!warning] Most common mistake
> To show a **new** problem X is NP-hard, reduce a **known** NPC problem **to X** (known ≤p X). Reducing X to a known NPC problem proves nothing about X being hard.

## Proving X is NP-complete (recipe, CLRS 34.4)
1. Show **X ∈ NP**: describe a certificate and a polynomial-time verifier.
2. Pick a known NP-complete problem L.
3. Give a polynomial-time reduction f mapping instances of L to instances of X.
4. Prove: x ∈ L ⟺ f(x) ∈ X (both directions!).

## Example: CLIQUE ≤p VERTEX-COVER (34.5, in case it was covered)
> [!tip] The clique and vertex-cover link in plain words
> A clique is a set of vertices where every two are joined by an edge. A vertex cover is a set of vertices that touches every edge. The complement graph $\bar G$ has an edge exactly where G has none. A set C is a clique in G when no edge of $\bar G$ has both ends in C. That holds exactly when every edge of $\bar G$ has an end among the other vertices, V − C. So V − C is a vertex cover of $\bar G$, and its size is |V| − k when C has k vertices.

G has a clique of size k ⟺ the complement graph $\bar G$ has a vertex cover of size |V| − k. Building $\bar G$ takes polynomial time.

## Simple reduction examples
- **Bipartite matching ≤p max flow** (that's what [[Bipartite Matching via Max Flow]] is).
- **Single-destination shortest paths ≤p single-source:** reverse every edge.
- **HAM-CYCLE ≤p TSP:** complete graph, cost 0 for edges in G and 1 otherwise, k = 0.

## 2-mark questions
> [!question]- What two conditions must a reduction from A to B satisfy?
> It runs in polynomial time, and α is a yes-instance of A ⟺ f(α) is a yes-instance of B.

> [!question]- To prove problem X is NP-hard, which direction do you reduce?
> From a known NP-complete problem **to** X.

> [!question]- Is ≤p transitive?
> Yes. Composing two polynomial-time reductions gives a polynomial-time reduction.
