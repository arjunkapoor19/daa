---
aliases: [Strassen, Strassen's Method, CLRS 4.2]
tags: [daa, ch4]
---
# Strassen's Algorithm (CLRS 4.2)
Back to [[00 Home]] · Part of [[Divide and Conquer]] · Improves [[Matrix Multiplication]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Multiply two n × n matrices in less than $\Theta(n^3)$ time.
>
> **Idea.** The simple block method needs 8 products of n/2 × n/2 blocks. Strassen finds 7 products whose sums and differences still give all four blocks of C. Adding or subtracting two blocks is cheap, $\Theta(n^2)$. Each block product is a full recursive call, which is expensive. Using 7 calls instead of 8 at every level of the recursion cuts the number of leaves from $n^{\lg 8} = n^3$ to $n^{\lg 7}$, about $n^{2.81}$. The leaves dominate the running time, so the time drops to $\Theta(n^{\lg 7})$.

**Idea:** use **7** recursive multiplications instead of 8, at the cost of a constant number of extra $\Theta(n^2)$ matrix additions.

> [!tip] The recurrence in plain words
> $7T(n/2)$ is the 7 recursive products, each on blocks of half the size. $\Theta(n^2)$ is the cost of a constant number of block additions and subtractions, since each one touches $(n/2)^2$ entries. $\lg 7$ means $\log_2 7$. The [[Master Theorem]] compares $n^2$ with $n^{\lg 7}$. The recursive calls win, so they set the running time.

$$T(n) = 7T(n/2) + \Theta(n^2) \;\Rightarrow\; \Theta(n^{\lg 7}) \approx \Theta(n^{2.81})$$
([[Master Theorem]] case 1: $n^2 = O(n^{\lg 7-\epsilon})$.)

## The four steps
1. Partition $A$, $B$, $C$ into $n/2\times n/2$ blocks: $\Theta(1)$ with index calculation.
2. Create **10 matrices** $S_1..S_{10}$, each a sum or difference of two blocks: $\Theta(n^2)$.
3. Recursively compute **7 products** $P_1..P_7$: $7T(n/2)$.
4. Combine the $P_i$ into the four blocks of $C$: $\Theta(n^2)$.

## The formulas (CLRS 4e)
> [!tip] The formulas in plain words
> Each $S_i$ is one addition or subtraction of two blocks. Each $P_i$ is one recursive multiplication. When you expand the $P_i$ and add them as the combine step says, the unwanted terms cancel, and each block of C comes out right. The 2-mark question below checks this for $C_{12}$.

| S | | P | |
|---|---|---|---|
| $S_1 = B_{12} - B_{22}$ | | $P_1 = A_{11}\cdot S_1$ | $= A_{11}B_{12} - A_{11}B_{22}$ |
| $S_2 = A_{11} + A_{12}$ | | $P_2 = S_2 \cdot B_{22}$ | $= A_{11}B_{22}+A_{12}B_{22}$ |
| $S_3 = A_{21} + A_{22}$ | | $P_3 = S_3\cdot B_{11}$ | $= A_{21}B_{11}+A_{22}B_{11}$ |
| $S_4 = B_{21} - B_{11}$ | | $P_4 = A_{22}\cdot S_4$ | $= A_{22}B_{21}-A_{22}B_{11}$ |
| $S_5 = A_{11} + A_{22}$ | | $P_5 = S_5\cdot S_6$ | |
| $S_6 = B_{11} + B_{22}$ | | $P_6 = S_7 \cdot S_8$ | |
| $S_7 = A_{12} - A_{22}$ | | $P_7 = S_9\cdot S_{10}$ | |
| $S_8 = B_{21} + B_{22}$ | | | |
| $S_9 = A_{11} - A_{21}$ | | | |
| $S_{10} = B_{11}+B_{12}$ | | | |

**Combine:**
- $C_{11} = P_5 + P_4 - P_2 + P_6$
- $C_{12} = P_1 + P_2$
- $C_{21} = P_3 + P_4$
- $C_{22} = P_5 + P_1 - P_3 - P_7$

> [!tip] Memory hook
> $C_{12}$ and $C_{21}$ are each a sum of two products (1+2, 3+4). The diagonal blocks use $P_5$ plus corrections: $C_{11}$ adds $P_4, P_6$ and subtracts $P_2$; $C_{22}$ adds $P_1$ and subtracts $P_3, P_7$.

**Additions count:** 10 (step 2) + 8 (step 4) = **18** additions/subtractions of $n/2 \times n/2$ matrices.

## Practical notes (CLRS)
- Larger constant factor, so it only pays off for large $n$. Implementations switch to the naive method below a crossover size.
- Less numerically stable. Not ideal for sparse matrices.
- If $n$ isn't a power of 2, pad with zeros. Asymptotics unchanged.
- The best known exponent today is about 2.37.

## 2-mark questions
> [!question]- Why is Strassen faster than simple D&C?
> It needs 7 multiplications instead of 8. $T(n)=7T(n/2)+\Theta(n^2)$ gives $n^{\lg 7}\approx n^{2.81}$ instead of $n^3$. The extra additions only cost $\Theta(n^2)$, which is lower order.

> [!question]- Compute $C_{12}$ using Strassen and verify.
> $P_1+P_2 = A_{11}B_{12}-A_{11}B_{22}+A_{11}B_{22}+A_{12}B_{22} = A_{11}B_{12}+A_{12}B_{22}$ ✓

> [!question]- If someone found a way with 6 multiplications of n/3-size blocks... is it better?
> $T(n)=6T(n/3)+\Theta(n^2)$: $\log_3 6 \approx 1.63 < 2$, so it's case 3 with $\Theta(n^2)$. (Impossible in reality, but it's a typical trick question that tests the master theorem.) More realistically: $k$ multiplications of $n/3$ blocks beat Strassen iff $\log_3 k < \lg 7$, i.e. $k \le 21$.
