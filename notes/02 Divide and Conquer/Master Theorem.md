---
aliases: [Master Method, Master Recurrence, Watershed Function, CLRS 4.5]
tags: [daa, ch4, high-yield]
---
# Master Theorem (CLRS 4.5)
Back to [[00 Home]] · Part of [[Divide and Conquer]] · Proof: [[Master Theorem Proof]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Solve a recurrence of the form $T(n) = aT(n/b) + f(n)$ without drawing a tree or doing induction. Here a is the number of subproblems, n/b is the size of each one, and f(n) is the work done outside the recursive calls.
>
> **Idea.** In the recursion tree, work happens in two places. The root does f(n). The bottom level has $n^{\log_b a}$ leaves, each doing constant work. Compare f(n) with $n^{\log_b a}$. If $n^{\log_b a}$ is bigger by at least a factor of $n^\epsilon$, the leaves set the answer. If f(n) equals $n^{\log_b a}$ times $\lg^k n$ for some $k \ge 0$, so f is never smaller than $n^{\log_b a}$, the work is spread across all the levels, and adding them up gives one extra $\lg n$. If f(n) is bigger by at least a factor of $n^\epsilon$, and the work shrinks from each level to the next, the root sets the answer.

For a **master recurrence** $T(n) = aT(n/b) + f(n)$ with $a > 0$, $b>1$ constants and $f$ the **driving function**, compare $f(n)$ with the **watershed function** $n^{\log_b a}$.

> [!tip] The three cases in plain words
> - Case 1. f(n) is smaller than $n^{\log_b a}$ by at least a factor of $n^\epsilon$, for some constant $\epsilon > 0$. The leaves do most of the work. The answer is $\Theta(n^{\log_b a})$.
> - Case 2. f(n) is $n^{\log_b a}$ times $\lg^k n$ for some constant $k \ge 0$, up to constant factors. If f is smaller than $n^{\log_b a}$ by only a log factor, no case applies. Every level contributes, so the answer gains one more $\lg n$ factor.
> - Case 3. f(n) is larger than $n^{\log_b a}$ by at least a factor of $n^\epsilon$. You must also check the regularity condition. It says the non-recursive work of the a children, $a f(n/b)$, is at most c times the non-recursive work of the parent, $f(n)$, for some constant c < 1 and all large enough n. Then the root does most of the work, and the answer is $\Theta(f(n))$.
> - If f(n) falls between the cases, for example smaller than $n^{\log_b a}$ by only a $\lg n$ factor, the theorem gives no answer.

> [!important] The three cases (CLRS 4th ed.)
> 1. If $f(n) = O(n^{\log_b a - \epsilon})$ for some $\epsilon>0$: **$T(n) = \Theta(n^{\log_b a})$**
> 2. If $f(n) = \Theta(n^{\log_b a}\lg^k n)$ for some $k \ge 0$: **$T(n) = \Theta(n^{\log_b a}\lg^{k+1} n)$**
> 3. If $f(n) = \Omega(n^{\log_b a+\epsilon})$ for some $\epsilon>0$, **and** the regularity condition $a f(n/b)\le c f(n)$ holds for some $c<1$ and all large $n$: **$T(n)=\Theta(f(n))$**

In words: case 1, the watershed wins *polynomially*. Case 2, they are equal up to a polylog. Case 3, $f$ wins polynomially.

> [!note] 4th-edition differences
> - Case 2 has the $\lg^k n$ generalisation ($k\ge0$). The 3rd edition only had $k=0$.
> - $a$ just needs to be $>0$ (3e said $a\ge1$).
> - Floors and ceilings are fine. $n/b$ can mean $\lfloor n/b\rfloor$ or $\lceil n/b \rceil$.

## The gaps (where it does NOT apply)
- Between cases 1 and 2: $f$ is smaller than the watershed but not polynomially smaller, e.g. $f = n^{\log_b a}/\lg n$.
- Between cases 2 and 3: $f$ is bigger but not polynomially bigger. In 4e case 2 covers $n^{\log_b a}\lg^k n$ for $k \ge 0$, so this gap is smaller than in 3e.
- Case 3 with the regularity condition failing (rare for normal functions).
- Not of the form $aT(n/b)$: e.g. $T(n-1)$, $T(n/3)+T(2n/3)$, $a$ not constant ($2^nT(n/2)$), negative $f$.

## Worked examples (practise until instant)
| Recurrence | $n^{\log_b a}$ | Case | Answer |
|---|---|---|---|
| $T(n)=9T(n/3)+n$ | $n^2$ | 1 ($n = O(n^{2-1})$) | $\Theta(n^2)$ |
| $T(n)=T(2n/3)+1$ | $n^0 = 1$ | 2, $k=0$ | $\Theta(\lg n)$ |
| $T(n)=3T(n/4)+n\lg n$ | $n^{0.793}$ | 3 (regularity: $3(n/4)\lg(n/4)\le \frac34 n\lg n$) | $\Theta(n\lg n)$ |
| $T(n)=2T(n/2)+n\lg n$ | $n$ | 2, $k=1$ | $\Theta(n\lg^2 n)$ |
| $T(n)=2T(n/2)+n$ | $n$ | 2, $k=0$ | $\Theta(n \lg n)$ |
| $T(n)=8T(n/2)+\Theta(1)$ | $n^3$ | 1 | $\Theta(n^3)$ [[Matrix Multiplication]] |
| $T(n)=7T(n/2)+\Theta(n^2)$ | $n^{2.81}$ | 1 | $\Theta(n^{\lg 7})$ [[Strassen's Algorithm]] |
| $T(n)=4T(n/2)+n^2$ | $n^2$ | 2 | $\Theta(n^2\lg n)$ |
| $T(n)=4T(n/2)+n^3$ | $n^2$ | 3 | $\Theta(n^3)$ |
| $T(n)=2T(n/4)+\sqrt n$ | $n^{1/2}$ | 2 | $\Theta(\sqrt n\lg n)$ |
| $T(n)=2T(n/4)+1$ | $n^{1/2}$ | 1 | $\Theta(\sqrt n)$ |
| $T(n)=2T(n/4)+n$ | $n^{1/2}$ | 3 | $\Theta(n)$ |
| $T(n)=16T(n/4)+n^2$ | $n^2$ | 2 | $\Theta(n^2\lg n)$ |
| $T(n)=2T(n/2)+n/\lg n$ | $n$ | **gap** (k = −1 not allowed) | $\Theta(n\lg\lg n)$ via the sum $\sum n/\lg(n/2^j)$ |
| $T(n)=T(n/2)+2^n$ | 1 | 3 | $\Theta(2^n)$ |
| $T(n)=\sqrt2\,T(n/2)+\lg n$ | $\sqrt n$ | 1 | $\Theta(\sqrt n)$ |
| $T(n)=0.5T(n/2)+1/n$ | $n^{-1}$ | 2 (4e allows a = 0.5) | $\Theta(\lg n / n)$ |

> [!tip] Procedure under exam pressure
> 1. Write down $a$, $b$, $f(n)$.
> 2. Compute $\log_b a$ and write $n^{\log_b a}$.
> 3. Compare with $f(n)$. Is the ratio a polynomial $n^\epsilon$, or only a $\lg$ factor?
> 4. Case 3? **State and check regularity.** Examiners give marks for it.
> 5. Write the answer with Θ.

## 2-mark questions
> [!question]- Can the master theorem solve $T(n)=2T(n/2)+n\lg n$?
> In **4e, yes**: case 2 with $k=1$ gives $\Theta(n\lg^2 n)$. (In the 3rd edition this was a "gap" example, so watch which version your prof uses.)

> [!question]- State the regularity condition. Why is it needed?
> $af(n/b) \le cf(n)$ for some $c<1$ and all large $n$. It makes the level costs of the recursion tree decrease geometrically, so the root dominates.

> [!question]- Solve $T(n) = 4T(n/2) + n^2\sqrt n$.
> $n^{\log_2 4}=n^2$ and $f = n^{2.5} = \Omega(n^{2+0.5})$. Regularity: $4(n/2)^{2.5} = n^{2.5}/\sqrt2 \le c\,n^{2.5}$ with $c = 1/\sqrt 2$. Case 3: $\Theta(n^{2.5})$.
