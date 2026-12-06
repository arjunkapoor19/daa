---
aliases: [Flow Network, Maximum Flow, Max Flow, Flow Conservation, Capacity Constraint, Antiparallel Edges, Supersource, CLRS 24.1]
tags: [daa, ch24, high-yield]
---
# Flow Networks (CLRS 24.1)
Back to [[00 Home]] · Next: [[Ford-Fulkerson]] → [[Max-Flow Min-Cut Theorem]] → [[Edmonds-Karp]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** You have a network of one-way pipes. Each pipe has a capacity, the most it can carry. You want to send as much as possible from a source vertex s to a sink vertex t.
>
> **Idea.** A flow puts a number on each edge that says how much the edge carries. Two rules make it a real flow. No edge carries more than its capacity. Every vertex except s and t passes on exactly what it receives. The value of the flow is the net amount that leaves s. The maximum-flow problem asks for a flow with the largest value.
>
> **Picture it.** Water pipes run from a pumping station s to a city t. No pipe can carry more than its capacity, and the junctions don't store or leak water.

A **flow network** $G=(V,E)$ is a directed graph where:
- every edge has a **capacity** $c(u,v)\ge0$, and $c(u,v)=0$ if $(u,v)\notin E$
- **no antiparallel edges**: if $(u,v)\in E$ then $(v,u)\notin E$ (CLRS 4e assumption)
- no self-loops
- there is a **source** s and a **sink** t, and every vertex lies on some s⇝t path, so $|E|\ge|V|-1$

## Flow $f: V\times V\to\mathbb R$

> [!tip] The flow rules in plain words
> $f: V\times V\to\mathbb R$ means that f gives a real number to every ordered pair of vertices. $f(u,v)$ is how much moves from u to v. The capacity constraint says the amount on an edge is never negative and never above the capacity $c(u,v)$. A pair with no edge has capacity 0, so it carries nothing. Flow conservation says that at every vertex other than s and t, the total coming in equals the total going out. The sums run over every vertex v. The value $|f|$ is the total leaving s minus the total entering s. Here the bars mean the size of the flow, as [[Notation]] explains.

1. **Capacity constraint:** $0\le f(u,v)\le c(u,v)$ for all u, v
2. **Flow conservation:** for all $u\in V-\{s,t\}$: $\sum_{v}f(v,u) = \sum_v f(u,v)$ (flow in = flow out)

**Value:** $|f| = \sum_v f(s,v) - \sum_v f(v,s)$ (net flow out of the source).
**Maximum-flow problem:** find a flow of maximum value.

## How it works, step by step
To check whether the numbers on the edges form a flow, and to find its value, follow these steps.
1. For every edge, check that its flow is at least 0 and at most its capacity.
2. For every vertex except s and t, add up the flow on the edges coming in. Then add up the flow on the edges going out. The two totals must be equal.
3. Add up the flow on the edges leaving s. Subtract the flow on any edges entering s. The result is the value $|f|$.

## Modelling tricks
| Situation | Fix |
|---|---|
| Antiparallel edges (u,v) and (v,u) | Split one: add a new vertex x and replace (v,u) with (v,x) and (x,u), both with capacity c(v,u) |
| Multiple sources $s_1..s_m$ | Add a **supersource** s with $c(s,s_i)=\infty$ |
| Multiple sinks $t_1..t_n$ | Add a **supersink** t with $c(t_j,t)=\infty$ |
| Vertex capacities | Split v into $v_{in}\to v_{out}$ with capacity l(v) |

## Standard example (CLRS Fig 24.1, used throughout)
```
s→v1 16   s→v2 13   v1→v3 12   v2→v1 4   v2→v4 14
v3→v2 9   v3→t 20   v4→v3 7    v4→t 4
```
The maximum flow is **23**. See [[Edmonds-Karp]] for the trace.

## 2-mark questions
> [!question]- State the two constraints a flow must satisfy.
> Capacity constraint ($0\le f(u,v)\le c(u,v)$) and flow conservation (in = out at every vertex except s and t).

> [!question]- How do you handle antiparallel edges?
> Introduce a new vertex to split one of the two edges, so that no pair (u,v), (v,u) remains.

> [!question]- How do you reduce multiple-source, multiple-sink max flow to single source and sink?
> Add a supersource with infinite-capacity edges to every source and a supersink with infinite-capacity edges from every sink.
