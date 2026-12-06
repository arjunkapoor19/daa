---
aliases: [Matrix-Chain Multiplication, MCM, MATRIX-CHAIN-ORDER, Parenthesization, CLRS 14.2]
tags: [daa, ch14, high-yield]
---
# Matrix-Chain Multiplication (CLRS 14.2)
Back to [[00 Home]] · Technique: [[Dynamic Programming]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** You must multiply a chain of matrices. Every way of placing the parentheses gives the same product, but the number of scalar multiplications can differ a lot. Find the parenthesisation with the fewest.
>
> **Idea.** Any parenthesisation of $A_i \cdots A_j$ ends with one last multiplication, between the product of $A_i \cdots A_k$ and the product of $A_{k+1} \cdots A_j$, for some split point k. In a best parenthesisation, both halves must also be parenthesised in the best way. So try every k, add the stored best costs of the two halves and the cost of the last multiplication, and keep the cheapest. Solve short chains first, so the halves are always ready when you need them.

**Problem:** given a chain $A_1 A_2\cdots A_n$ where $A_i$ is $p_{i-1}\times p_i$, fully parenthesise it to minimise the number of **scalar multiplications**. (We aren't multiplying, just choosing the order.)

Multiplying a $p\times q$ by a $q\times r$ matrix costs $pqr$ scalar multiplications.

> [!tip] The brute-force count in plain words
> $P(n)$ is the number of ways to parenthesise a chain of n matrices. The last multiplication splits the chain after the k-th matrix, for some k from 1 to $n-1$. The left part can be parenthesised in $P(k)$ ways and the right part in $P(n-k)$ ways, so you multiply those counts and add over every k. The count grows exponentially, so trying every parenthesisation is far too slow.

**Brute force:** the number of parenthesisations $P(n)$ satisfies $P(n)=\sum_{k=1}^{n-1}P(k)P(n-k)$. These are the Catalan numbers, $\Omega(4^n/n^{3/2})$, so exponential.

## Recurrence
> [!tip] What each cell means
> $m[i,j]$ is the fewest scalar multiplications needed to compute the product $A_i A_{i+1} \cdots A_j$, which the note writes as $A_{i..j}$. A single matrix needs no multiplication, so $m[i,i] = 0$.
>
> For a longer chain, the last multiplication joins $A_{i..k}$, a $p_{i-1}\times p_k$ matrix, and $A_{k+1..j}$, a $p_k\times p_j$ matrix. That last step costs $p_{i-1}p_kp_j$. Computing the two halves costs $m[i,k]$ and $m[k+1,j]$. You do not know the best k in advance, so you try each one and take the min, because you want the cheapest order. $s[i,j]$ remembers the k that won.

Let $m[i,j]$ be the minimum cost of computing $A_{i..j}$.
$$m[i,j] = \begin{cases}0 & i=j\\ \min\limits_{i\le k<j}\{m[i,k]+m[k+1,j]+p_{i-1}\,p_k\,p_j\} & i<j\end{cases}$$
$s[i,j]$ stores the optimal split k.

Fill by **chain length** $l = 2..n$ (diagonal by diagonal). **$\Theta(n^3)$ time, $\Theta(n^2)$ space.**

## How it works, step by step
1. Set $m[i,i] = 0$ for every i. One matrix needs no multiplication.
2. Go through the chain lengths $l = 2, 3, \dots, n$ in order.
3. For each chain $A_i \cdots A_j$ of length l, try every split point k from i to $j-1$.
4. For each k, add the best cost of the left part, the best cost of the right part, and the cost of multiplying the two results, $p_{i-1}p_kp_j$.
5. Store the smallest total in $m[i,j]$, and store the k that gave it in $s[i,j]$.
6. When the loops end, $m[1,n]$ is the answer. To rebuild the parenthesisation, split $A_1 \cdots A_n$ at $s[1,n]$, then split each part at its own s value, and so on.

## Pseudocode

```
MATRIX-CHAIN-ORDER(p, n)
  for i = 1 to n:  m[i,i] = 0
  for l = 2 to n                    // chain length
      for i = 1 to n - l + 1
          j = i + l - 1
          m[i,j] = ∞
          for k = i to j - 1
              q = m[i,k] + m[k+1,j] + p[i-1]*p[k]*p[j]
              if q < m[i,j]:  m[i,j] = q;  s[i,j] = k

PRINT-OPTIMAL-PARENS(s, i, j)
  if i == j: print "A"i
  else print "("; PRINT(s, i, s[i,j]); PRINT(s, s[i,j]+1, j); print ")"
```

**Reading the pseudocode**
- `p` holds the dimensions $p_0, p_1, \dots, p_n$. Matrix $A_i$ is `p[i-1]` by `p[i]`. `n` is the number of matrices.
- `m[i,j]` holds the fewest multiplications for $A_i \cdots A_j$. `s[i,j]` holds the split k that achieves it.
- `l` is the chain length. Doing shorter chains first means `m[i,k]` and `m[k+1,j]` are already filled when you need them.
- `j = i + l - 1` is the last matrix of the chain that starts at i and has length l.
- `m[i,j] = ∞` means "nothing tried yet", so the first split tried always becomes the best so far.
- `q` is the total cost of splitting at k. The left result is `p[i-1]` by `p[k]` and the right result is `p[k]` by `p[j]`, so joining them costs `p[i-1]*p[k]*p[j]`.
- `PRINT` is short for a recursive call to PRINT-OPTIMAL-PARENS. For a single matrix it prints that matrix's name. Otherwise it prints an opening parenthesis, the left part of the best split, the right part, and a closing parenthesis.

## Worked example (small, exam size): p = ⟨5, 4, 6, 2, 7⟩
$A_1: 5\times4,\ A_2: 4\times6,\ A_3: 6\times2,\ A_4: 2\times7$

**l = 2**
- $m[1,2] = 5\cdot4\cdot6 = 120$
- $m[2,3] = 4\cdot6\cdot2 = 48$
- $m[3,4] = 6\cdot2\cdot7 = 84$

**l = 3**
- $m[1,3] = \min\{k=1: 0+48+5\cdot4\cdot2=88,\ \ k=2: 120+0+5\cdot6\cdot2=180\} = 88$ (s = 1)
- $m[2,4] = \min\{k=2: 0+84+4\cdot6\cdot7=252,\ \ k=3: 48+0+4\cdot2\cdot7=104\} = 104$ (s = 3)

**l = 4**
- $m[1,4] = \min\{k=1: 0+104+5\cdot4\cdot7=244,\ \ k=2: 120+84+5\cdot6\cdot7=414,\ \ k=3: 88+0+5\cdot2\cdot7=158\} = $ **158** (s = 3)

| m | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| 1 | 0 | 120 | 88 | **158** |
| 2 | | 0 | 48 | 104 |
| 3 | | | 0 | 84 |
| 4 | | | | 0 |

s[1,4]=3, s[1,3]=1, so the optimum is **$((A_1(A_2A_3))A_4)$**, cost 158.

## CLRS textbook example (memorise the answer)
p = ⟨30, 35, 15, 5, 10, 20, 25⟩ gives **m[1,6] = 15125**, parenthesisation **$((A_1(A_2A_3))((A_4A_5)A_6))$**. Also m[2,5] = 7125.

## Why greedy fails
"Always split where $p_k$ is smallest" or "multiply the cheapest pair first" don't always give the optimum. Only DP is safe.

## 2-mark questions
> [!question]- Cost of $((A_1A_2)A_3)$ vs $(A_1(A_2A_3))$ with dims 10×100, 100×5, 5×50?
> $(A_1A_2)A_3$: $10\cdot100\cdot5 + 10\cdot5\cdot50 = 5000+2500 = 7500$. $A_1(A_2A_3)$: $100\cdot5\cdot50 + 10\cdot100\cdot50=25000+50000=75000$. A 10× difference.

> [!question]- Time and space complexity of MATRIX-CHAIN-ORDER?
> $\Theta(n^3)$ time ($\Theta(n^2)$ entries × $O(n)$ choices each), $\Theta(n^2)$ space.

> [!question]- Show optimal substructure for MCM.
> If an optimal parenthesisation of $A_{i..j}$ splits at k, then its parenthesisation of $A_{i..k}$ must be optimal. Otherwise substitute a cheaper one and get a cheaper $A_{i..j}$ (cut-and-paste).

> [!question]- How many scalar multiplications for $A_{p\times q}\cdot B_{q \times r}$?
> $pqr$.
