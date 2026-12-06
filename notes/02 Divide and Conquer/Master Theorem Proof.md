---
aliases: [Continuous Master Theorem, Proof of Master Theorem, CLRS 4.6]
tags: [daa, ch4]
---
# Proof of the Continuous Master Theorem (CLRS 4.6)
Back to [[00 Home]] · Proves [[Master Theorem]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Show why the [[Master Theorem]] gives the answers it does.
>
> **Idea.** Lemma 4.2 writes the total cost as the cost of the leaves plus the cost of each level above them. Lemma 4.3 adds up the level costs. In case 1 the level costs stay below a bound that grows toward the bottom, so the levels add up to no more than a constant times the leaf cost. In case 2 no level costs more than a constant times the root's cost, and the top half of the levels each cost at least a constant fraction of it, so the total is about the root's cost times the number of levels. In case 3 the level costs shrink toward the bottom, so the root's f(n) dominates.

CLRS proves it for real-valued $n$ (no floors or ceilings) in two lemmas. Know the **structure**. A full derivation is unlikely in the exam, but a 2-mark "what is g(n)" or "sketch the proof" question is possible.

## Lemma 4.2: reduce to a sum
> [!tip] Lemma 4.2 in plain words
> The sum symbol $\sum$ adds one term per level of the recursion tree. It runs from the root at j = 0 down to the deepest level above the leaves. Level j has $a^j$ subproblems, each of size $n/b^j$, so the level costs $a^j f(n/b^j)$. The leaves add their own cost, $\Theta(n^{\log_b a})$. The lemma says T(n) equals the leaf cost plus the sum of all the level costs.

For $T(n) = \Theta(1)$ when $0 \le n < 1$ and $T(n) = aT(n/b)+f(n)$ when $n \ge 1$,
$$T(n) = \Theta(n^{\log_b a}) + \sum_{j=0}^{\lfloor\log_b n\rfloor} a^j f(n/b^j)$$
This is just the [[Recursion Tree Method|recursion tree]]: the $a^{\log_b n} = n^{\log_b a}$ leaves cost $\Theta(1)$ each, and level $j$ costs $a^jf(n/b^j)$.

## Lemma 4.3: bound the sum $g(n) = \sum_j a^j f(n/b^j)$
> [!tip] Lemma 4.3 in plain words
> g(n) is the sum of the level costs, without the leaves. A geometric series is a sum where each term is a fixed multiple of the term before it. If the terms grow, the sum is at most a constant times its last term. If the terms shrink, the sum is at most a constant times its first term. Case 1 uses the first fact, so g(n) is at most a constant times the deepest level's bound. Case 3 uses the second fact, so g(n) is at most a constant times f(n). In case 2 there are about $\log_b n$ levels. Each level costs at most a constant times $n^{\log_b a}\lg^k n$, and the top half of the levels each cost at least a constant fraction of that. So the sum is that amount times about $\log_b n$, which is one extra $\lg n$ factor.

1. **Case 1** ($f = O(n^{\log_b a-\epsilon})$): substitute. You get $n^{\log_b a-\epsilon}\sum_j (b^\epsilon)^j$, an **increasing geometric** series whose sum is dominated by the last term, so $g(n) = O(n^{\log_b a})$.
2. **Case 2** ($f=\Theta(n^{\log_b a}\lg^k n)$): each term is $\Theta(n^{\log_b a}\lg^k(n/b^j))$, and there are $\Theta(\lg n)$ terms of roughly equal size, so $g(n) = \Theta(n^{\log_b a}\lg^{k+1} n)$.
3. **Case 3** (regularity $af(n/b)\le cf(n)$): iterating gives $a^jf(n/b^j)\le c^jf(n)$, a **decreasing geometric** series, so $g(n) \le f(n)/(1-c) = O(f(n))$. Also $g(n)\ge f(n)$ (the $j=0$ term), so $g(n)=\Theta(f(n))$.

Then $T(n) = \Theta(n^{\log_b a}) + g(n)$ gives each case. Case 3 additionally uses the fact that regularity implies $f(n) = \Omega(n^{\log_b a + \epsilon})$.

## Key identity used everywhere
> [!tip] Why the identity matters, in plain words
> A tree of height $\log_b n$ where every call makes a subcalls has $a^{\log_b n}$ leaves. That form is hard to compare with f(n). The identity rewrites the same number as a power of n, $n^{\log_b a}$, so you can compare it with f(n) directly.

$a^{\log_b n} = n^{\log_b a}$ (take $\log_b$ of both sides: $\log_b n\cdot\log_b a$ both ways).

## 2-mark question
> [!question]- In the recursion tree for the master recurrence, what is the total cost at depth j and how many leaves are there?
> Depth $j$: $a^j$ nodes, each costing $f(n/b^j)$, total $a^jf(n/b^j)$. Leaves: $a^{\log_b n}=n^{\log_b a}$, each $\Theta(1)$.
