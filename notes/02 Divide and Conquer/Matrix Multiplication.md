---
aliases: [Square Matrix Multiply, MATRIX-MULTIPLY, MATRIX-MULTIPLY-RECURSIVE, CLRS 4.1]
tags: [daa, ch4]
---
# Multiplying Square Matrices (CLRS 4.1)
Back to [[00 Home]] · Part of [[Divide and Conquer]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Multiply two n × n matrices A and B to get C. Entry $c_{ij}$ comes from row i of A and column j of B. You multiply their entries in pairs and add up the products.
>
> **Idea.** The direct method computes each of the $n^2$ entries with n multiplications, so it takes $\Theta(n^3)$ time. Divide and conquer cuts each matrix into four blocks of size n/2 × n/2 and multiplies the blocks as if they were single numbers. That needs 8 block products. Eight subproblems of half the size give $n^{\log_2 8} = n^3$ again, so splitting alone does not help. You need fewer than 8 products, and that is what [[Strassen's Algorithm]] does.

$C = A\cdot B$ with $c_{ij} = \sum_{k=1}^n a_{ik}\, b_{kj}$. CLRS 4e actually computes $C = C + A\cdot B$.

## Straightforward: MATRIX-MULTIPLY
Three nested loops, so $\Theta(n^3)$.

## Simple divide and conquer: MATRIX-MULTIPLY-RECURSIVE
> [!tip] Block multiplication in plain words
> Treat each n/2 × n/2 block as one entry of a 2 × 2 matrix. The usual 2 × 2 rule then works, with block products in place of number products. $C_{11}$, the top-left block of C, is the first row of blocks of A times the first column of blocks of B, which gives $A_{11}B_{11} + A_{12}B_{21}$. Each of the four blocks of C needs two block products, so there are 8 in total.

Partition each $n\times n$ matrix (where $n$ is a power of 2) into four $n/2 \times n/2$ blocks:
$$\begin{pmatrix}C_{11}&C_{12}\\C_{21}&C_{22}\end{pmatrix} = \begin{pmatrix}A_{11}&A_{12}\\A_{21}&A_{22}\end{pmatrix}\begin{pmatrix}B_{11}&B_{12}\\B_{21}&B_{22}\end{pmatrix}$$
- $C_{11} = A_{11}B_{11} + A_{12}B_{21}$
- $C_{12} = A_{11}B_{12} + A_{12}B_{22}$
- $C_{21} = A_{21}B_{11} + A_{22}B_{21}$
- $C_{22} = A_{21}B_{12} + A_{22}B_{22}$

That's **8 recursive multiplications** of size $n/2$.

> [!tip] Index calculation in plain words
> With index calculation, you describe a block by its row and column ranges inside the original matrix, so you copy nothing. That takes constant time. Copying the entries of each block into a new matrix takes $\Theta(n^2)$ time. Both versions solve to $\Theta(n^3)$, because the work inside the 8 recursive calls outweighs either partitioning cost.

**Recurrence:**
- With **index calculation**, partitioning costs $\Theta(1)$: $T(n) = 8T(n/2) + \Theta(1)$
- If you **copy** the submatrices, partitioning costs $\Theta(n^2)$: $T(n) = 8T(n/2)+\Theta(n^2)$

Either way $n^{\log_2 8}=n^3$ dominates ([[Master Theorem]] case 1), so **$T(n)=\Theta(n^3)$**. Plain D&C gives no speedup.

> [!tip] Why not faster?
> The tree is "bushy". The 8 branches give $8^{\lg n} = n^3$ leaves. To win you have to **cut the branching factor**, which is exactly what [[Strassen's Algorithm]] does (8 → 7).

## 2-mark questions
> [!question]- What is the recurrence of MATRIX-MULTIPLY-RECURSIVE and its solution?
> $T(n) = 8T(n/2)+\Theta(1)$, which is $\Theta(n^3)$ by master case 1, since $\log_2 8 = 3$.

> [!question]- Does copying submatrices change the asymptotic time?
> No. $T(n) = 8T(n/2)+\Theta(n^2)$ is still $\Theta(n^3)$, because $n^2 = O(n^{3-\epsilon})$.
