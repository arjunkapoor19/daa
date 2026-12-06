---
aliases: [Max Flow Min Cut, Min Cut, Minimum Cut, Cut of Flow Network, Cut Capacity, Net Flow Across Cut, CLRS 24.2 cuts]
tags: [daa, ch24, high-yield]
---
# Cuts and the Max-Flow Min-Cut Theorem (CLRS 24.2)
Back to [[00 Home]] · Algorithm: [[Ford-Fulkerson]] · Setup: [[Flow Networks]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** How do you know that a flow is the largest possible? You need proof that no bigger flow exists.
>
> **Idea.** Split the vertices into two groups, S that holds s and T that holds t. This split is a cut. Every unit of flow from s to t must cross from S to T. So no flow can be bigger than the total capacity of the edges from S to T. The theorem says this bound is tight. The largest flow value equals the smallest cut capacity. When [[Ford-Fulkerson]] stops, the vertices it can still reach from s form such a smallest cut.

## Cut $(S,T)$ of a flow network
A partition of V into S and $T=V-S$ with $s\in S$ and $t\in T$.

- **Net flow across the cut:** $f(S,T)=\sum_{u\in S}\sum_{v\in T}f(u,v) - \sum_{u\in S}\sum_{v\in T}f(v,u)$ (forward minus backward)
- **Capacity of the cut:** $c(S,T) = \sum_{u\in S}\sum_{v\in T} c(u,v)$. **Only forward edges (S→T) count.** Edges T→S contribute nothing.
- A **minimum cut** has the smallest capacity of any cut.

> [!tip] Cuts in plain words
> $f(S,T)$ is the flow going from S to T minus the flow coming back from T to S. Lemma 24.4 says this net amount is the same for every cut, and it equals the flow value $|f|$. The reason is that vertices other than s and t keep nothing. So everything that leaves s crosses the cut once, on net. The capacity $c(S,T)$ counts only the edges from S to T. The flow on each of those edges is at most its capacity, and the flow coming back from T to S is at least 0. So $|f|$ can't exceed $c(S,T)$. That is Corollary 24.5.

**Lemma 24.4:** for any cut, $f(S,T)=|f|$. The net flow across every cut is the same.
**Corollary 24.5:** $|f|\le c(S,T)$ for any flow f and any cut. So max flow ≤ min cut.

> [!tip] The theorem in plain words
> If one of the three statements holds, all three hold. Suppose no augmenting path is left. Call S the set of vertices you can still reach from s in $G_f$. Every edge from S to the rest is full, or you could reach further. Every edge from the rest back into S carries nothing, or its reverse edge would let you reach further. So the net flow across this cut equals its capacity. No flow can beat any cut's capacity, so this flow is a maximum flow, and this cut is a minimum cut.

> [!important] Theorem 24.6 (Max-flow min-cut)
> For a flow f in G, the following are **equivalent**:
> 1. f is a maximum flow in G.
> 2. The residual network $G_f$ contains **no augmenting path**.
> 3. $|f| = c(S,T)$ for some cut (S,T) of G.
>
> *Proof:* (1⇒2) if there were an augmenting path, we could increase f. (2⇒3) let S = {vertices reachable from s in $G_f$} and T = V − S. Then t ∈ T. Every edge S→T is saturated ($f=c$), otherwise it would be in $G_f$. Every edge T→S carries zero flow, otherwise its reverse would be in $G_f$. So $f(S,T)=c(S,T)$, and $|f| = f(S,T)$. (3⇒1) $|f|\le c(S',T')$ for every cut, so equality means f is maximum. ∎

## How to find the min cut (exam procedure)
1. Run [[Ford-Fulkerson]] or [[Edmonds-Karp]] to get the max flow.
2. In the final $G_f$, S = vertices **reachable from s**.
3. The cut edges are the original edges from S to T. They are all saturated.

**CLRS example:** max flow 23. Final reachable set S = {s, v1, v2, v4}, T = {v3, t}.
Cut capacity: c(v1,v3) + c(v4,v3) + c(v4,t) = 12 + 7 + 4 = **23** ✓. (Edge v3→v2 goes from T to S, so it isn't counted.)

## 2-mark questions
> [!question]- Compute c(S,T) and f(S,T) for S = {s, v1, v2}, T = {v3, v4, t} in the CLRS network with the max flow.
> Capacity: c(v1,v3) + c(v2,v4) = 12 + 14 = 26 (v3→v2 is backward and not counted). Net flow: f(v1,v3) + f(v2,v4) − f(v3,v2) = 12 + 11 − 0 = 23 = |f|.

> [!question]- State the max-flow min-cut theorem.
> The value of a maximum flow equals the capacity of a minimum cut. Equivalently: f is maximum ⟺ $G_f$ has no augmenting path ⟺ |f| = c(S,T) for some cut.

> [!question]- Why does the capacity of a cut ignore edges from T to S?
> The capacity bounds how much can flow from S to T. Flow on a backward edge only reduces the net flow across the cut, so it can never help flow get from S to T. (For a minimum cut, every backward edge carries 0 flow in a maximum flow.)
