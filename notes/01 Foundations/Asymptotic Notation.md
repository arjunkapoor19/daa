---
aliases: [Big-O, Big O, Theta, Omega, Big-Theta, Big-Omega, little-o, little-omega, O-notation, CLRS 3.1, CLRS 3.2]
tags: [daa, ch3]
---
# Asymptotic Notation (CLRS 3.1, 3.2)
Back to [[00 Home]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** You want to compare how running times grow as the input size n gets large. You don't want the answer to depend on the machine, on constant factors, or on small inputs.
>
> **Idea.** Keep only the growth rate. $f(n) = O(g(n))$ says that once n is past some starting point $n_0$, f stays at or below a constant multiple of g. $\Omega$ says f stays at or above a constant multiple of g. $\Theta$ says both hold, so f and g grow at the same rate. Little o and little $\omega$ are the strict versions. With o, f grows strictly slower than g. With $\omega$, f grows strictly faster. The constant c absorbs machine speed. The starting point $n_0$ lets you ignore small inputs.
>
> **Picture it.** Draw f(n) and $c\,g(n)$ on one graph. $f(n) = O(g(n))$ says that to the right of $n_0$, the curve of f never rises above the curve of $c\,g(n)$.

> [!tip] The definitions in plain words
> Read $\exists$ as "there exist". For O, you choose a constant c and a starting point $n_0$. If $f(n) \le c\,g(n)$ holds for every n from $n_0$ on, then $f(n) = O(g(n))$. For $\Omega$, flip the inequality. For $\Theta$, you need two constants, $c_1$ and $c_2$, so that f stays between $c_1 g(n)$ and $c_2 g(n)$. For o and $\omega$ you don't get to choose c. The inequality must hold for every c > 0, however small for o and however large for $\omega$, with a starting point that may depend on c. That is why o means the ratio f/g shrinks to 0. The "$0 \le$" part says the functions are not negative for large n.

## Formal definitions (memorise these word for word)
| Notation | Definition | Read as |
|---|---|---|
| $f(n)=O(g(n))$ | $\exists\, c>0, n_0>0$ such that $0 \le f(n) \le c\,g(n)$ for all $n \ge n_0$ | asymptotic **upper** bound ("≤") |
| $f(n)=\Omega(g(n))$ | $\exists\, c>0, n_0>0$ such that $0 \le c\,g(n) \le f(n)$ for all $n\ge n_0$ | asymptotic **lower** bound ("≥") |
| $f(n)=\Theta(g(n))$ | $\exists\, c_1,c_2>0, n_0$ such that $0\le c_1 g(n)\le f(n)\le c_2 g(n)$ for all $n\ge n_0$ | **tight** bound ("=") |
| $f(n)=o(g(n))$ | for **every** $c>0$ there is an $n_0$ with $0\le f(n) < c\,g(n)$ for all $n\ge n_0$; equivalently $\lim f/g = 0$ | strict upper ("<") |
| $f(n)=\omega(g(n))$ | for **every** $c>0$ there is an $n_0$ with $0\le c\,g(n) < f(n)$ for all $n \ge n_0$; $\lim f/g=\infty$ | strict lower (">") |

> [!important] Theorem 3.1
> $f(n)=\Theta(g(n)) \iff f(n)=O(g(n))$ **and** $f(n)=\Omega(g(n))$.

The difference between O and o: O needs the bound for **some** $c$, o needs it for **all** $c$.

## Properties
- **Transitivity**: holds for all five.
- **Reflexivity**: $f=O(f)$, $\Omega(f)$, $\Theta(f)$ (not o or ω).
- **Symmetry**: $f=\Theta(g) \iff g=\Theta(f)$.
- **Transpose symmetry**: $f=O(g)\iff g=\Omega(f)$; $f=o(g)\iff g=\omega(f)$.
- Not every pair is comparable: $n$ vs $n^{1+\sin n}$.

## Proving a bound (typical 2-mark)
> [!tip] How these proofs work, in plain words
> To prove a $\Theta$ bound, you name the constants. For the upper bound, make f bigger by replacing each smaller term with a multiple of g(n), then read off $c_2$. For the lower bound, make f smaller by dropping positive terms, then read off $c_1$. To prove that f is not O(g), assume the constants exist. Then show the inequality fails once n is large enough.

**Show $3n^2 + 10n = \Theta(n^2)$.** Upper: $3n^2+10n \le 3n^2+10n^2 = 13n^2$ for $n\ge1$, so $c_2=13$. Lower: $3n^2+10n\ge 3n^2$, so $c_1=3$, $n_0=1$. ∎

**Show $n^3 \ne O(n^2)$.** Suppose $n^3\le c n^2$ for $n\ge n_0$, so $n\le c$ for all large $n$. Contradiction. ∎

## Growth order to remember (slow → fast)
> [!tip] The growth order in plain words
> Read $\prec$ as "grows slower than". Each function in the chain grows slower than every function to its right. So for large n, it is smaller than any constant multiple of them. $\epsilon$ is a small positive constant, see [[Notation]]. $\lg^* n$, "log star of n", is the number of times you apply lg to n before the result drops to 1 or below.

$1 \prec \lg^* n \prec \lg\lg n \prec \lg n \prec \lg^k n \prec n^{\epsilon}\ (0<\epsilon<\tfrac12) \prec \sqrt n \prec n \prec n\lg n \prec n^2 \prec n^3 \prec 2^n \prec 3^n \prec n! \prec n^n \prec 2^{2^n}$

Useful facts:
- $\lg(n!) = \Theta(n\lg n)$ (Stirling)
- $n! = o(n^n)$, $n! = \omega(2^n)$
- $\log_a n = \Theta(\log_b n)$ (base doesn't matter)
- $2^{n+1} = O(2^n)$ ✅ but $2^{2n} \ne O(2^n)$ ❌ (it's $4^n$)
- $a^{\log_b n} = n^{\log_b a}$ (used constantly in [[Master Theorem]])
- Any polynomial is $o$ of any exponential: $n^b = o(a^n)$ for $a>1$.
- Any polylog is $o$ of any polynomial: $\lg^b n = o(n^a)$ for $a>0$.

## Traps
- "$O$" means *upper bound*, not "worst case". You can state a Θ bound on the best case.
- In $T(n) = 2T(n/2)+\Theta(n)$, the Θ stands for some anonymous function.
- $\Theta(1)$ means bounded by constants, **not** "exactly 1 step".

## 2-mark questions
> [!question]- Is $2^{n+1} = O(2^n)$? Is $2^{2n} = O(2^n)$?
> Yes: $2^{n+1} = 2\cdot 2^n$, so take $c=2$. No: $2^{2n}/2^n = 2^n \to\infty$, so no constant works.

> [!question]- Prove $\max(f,g) = \Theta(f+g)$ for non-negative f, g.
> $\tfrac12(f+g) \le \max(f,g) \le f+g$. Take $c_1=\tfrac12$, $c_2=1$.

> [!question]- Is $n\lg n = O(n^{1.01})$?
> Yes. $\lg n = o(n^{0.01})$, so $n\lg n = o(n^{1.01})$.

> [!question]- Difference between $O$ and $o$?
> $O$: there exist constants $c,n_0$ with $f\le cg$. $o$: for **every** $c>0$ some $n_0$ works, which means the ratio $f/g \to 0$.

Related: [[Master Theorem]], [[Complexity Cheat Sheet]]
