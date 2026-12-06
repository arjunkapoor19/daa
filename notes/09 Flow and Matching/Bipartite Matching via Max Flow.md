---
aliases: [Maximum Bipartite Matching, Bipartite Matching, Matching, Integrality Theorem, CLRS 24.3]
tags: [daa, ch24]
---
# Maximum Bipartite Matching via Flow (CLRS 24.3)
Back to [[00 Home]] · Uses [[Ford-Fulkerson]] · Faster: [[Hopcroft-Karp]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** You have two groups of vertices, L and R, and edges that say which pairs may be matched. Pick as many edges as possible so that no vertex is in two picked edges.
>
> **Idea.** Turn the problem into a max-flow problem. Add a source s with an edge to every vertex in L, and a sink t with an edge from every vertex in R. Point every original edge from L to R. Give every edge capacity 1. At most one unit can enter each L vertex, so at most one unit leaves it. The same holds for each R vertex and its edge to t. [[Ford-Fulkerson]] finds a flow in whole numbers, so every edge carries 0 or 1. The edges from L to R that carry 1 form a maximum matching.
>
> **Picture it.** Workers are on one side, jobs on the other, and an edge joins a worker to each job they can do. Each worker takes at most one job, and each job goes to at most one worker.

- **Matching:** a subset M ⊆ E such that every vertex is incident on at most one edge of M. A vertex is **matched** if it is, otherwise **unmatched**.
- **Maximum matching:** one of maximum cardinality.
- **Bipartite graph:** $V = L\cup R$ (disjoint), and every edge goes between L and R.
- **Perfect matching:** every vertex is matched.

## Reduction to max flow
Build the **corresponding flow network** G':
1. Add a source s and a sink t.
2. Add edges s→u for every u ∈ L, and v→t for every v ∈ R.
3. Direct each original edge from L to R.
4. **All capacities = 1.**

Run [[Ford-Fulkerson]]. A max flow corresponds to a max matching: the matched edges are the L→R edges with flow 1.

> [!tip] Why the flow answer is a matching, in plain words
> $|M|$ is the number of edges in the matching M. Lemma 24.9 works in both directions. A matching gives a flow. Send one unit from s through each matched edge to t. A flow in whole numbers gives a matching. Every edge carries 0 or 1, and the edges from L to R that carry 1 share no endpoint. A flow with fractions on its edges doesn't give a matching, and such maximum flows can exist. The integrality theorem says Ford-Fulkerson never returns one. With integer capacities, every bottleneck that Ford-Fulkerson finds is a whole number, so every flow it builds stays in whole numbers.

- **Lemma 24.9:** M is a matching in G ⟺ there is an **integer-valued** flow f in G' with |f| = |M|.
- **Theorem 24.10 (Integrality theorem):** if all capacities are integers, the max flow found by Ford-Fulkerson is **integer-valued**.
- **Corollary 24.11:** max matching size = max flow value in G'.

**Running time:** $|f^*|\le\min(|L|,|R|) = O(V)$, so Ford-Fulkerson takes **$O(VE)$**. (|E'| = Θ(E) because every vertex has degree ≥ 1.)

## Why integrality matters
Without it, a max flow could be fractional (e.g. 0.5 on several edges), and that wouldn't correspond to a matching. FF only ever adds integer bottlenecks, so the flow stays integral.

## 2-mark questions
> [!question]- How do you reduce bipartite matching to max flow?
> Add s→L and R→t, direct L→R, set all capacities to 1. Max flow value = max matching size.

> [!question]- What is the integrality theorem and why is it needed here?
> With integer capacities, Ford-Fulkerson yields an integer max flow. Here each edge then carries 0 or 1, which corresponds exactly to a matching.

> [!question]- Running time of bipartite matching via Ford-Fulkerson?
> $O(VE)$, since the max flow is at most |V|/2.
