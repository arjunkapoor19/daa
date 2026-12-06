---
aliases: [Substitution, Guess and Verify, CLRS 4.3]
tags: [daa, ch4]
---
# Substitution Method (CLRS 4.3)
Back to [[00 Home]] · Part of [[Divide and Conquer]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Prove that a guessed bound on a recurrence is correct.
>
> **Idea.** Guess the shape of the answer, such as $c\,n\lg n$ for some constant c. Then use induction. Assume the bound holds for the smaller inputs. Plug it into the right side of the recurrence, and show that the same bound, with the same constant c, comes out for n. Finally, check the small base cases directly.

1. **Guess** the form of the solution (from experience or from a [[Recursion Tree Method|recursion tree]]).
2. **Use induction** to find the constants and show the guess works.

You prove upper (O) and lower (Ω) bounds separately.

## Worked example: $T(n) = 2T(\lfloor n/2\rfloor) + \Theta(n)$, show $T(n)=O(n\lg n)$
> [!tip] The induction step in plain words
> You assume the bound for the smaller input $\lfloor n/2\rfloor$ and substitute it for $T(\lfloor n/2\rfloor)$. Here d is a constant with the $\Theta(n)$ term at most dn. Dropping the floor can only make the expression bigger, so the first inequality holds. Since $\lg(n/2) = \lg n - 1$, the expression becomes $cn\lg n - cn + dn$. If $c \ge d$, the $-cn$ cancels at least the $+dn$. You are left with at most $cn\lg n$, the same form you assumed.

Guess $T(n)\le c\,n\lg n$ for all $n\ge n_0$. Assume it holds for $\lfloor n/2\rfloor$:
$$T(n) \le 2c\lfloor n/2\rfloor\lg\lfloor n/2\rfloor + dn \le cn\lg(n/2)+dn = cn\lg n - cn + dn \le cn\lg n$$
This holds whenever $c \ge d$. Base case: pick $n_0=2$ and make $c$ large enough to cover $n = 2, 3$ (since $\lg 1 = 0$, you can't use $n=1$). ∎

## The "subtract a lower-order term" trick
> [!tip] The trick in plain words
> The guess $T(n)\le cn$ is right, but the induction leaves an extra $+d$ that you cannot remove. Subtracting a constant $d'$ from the guess gives you room. Each of the two recursive calls brings its own $-d'$, so you get $-2d'$. If $d' \ge d$, one $-d'$ cancels the $+d$, and the other $-d'$ keeps the form $cn - d'$. A stronger claim can be easier to prove by induction, because you also get to assume more.

$T(n) = 2T(n/2)+\Theta(1)$, guess $T(n)\le cn$:
$T(n)\le 2c(n/2)+d = cn+d$. That is **not** $\le cn$, so the proof fails even though the guess is right.

**Fix:** strengthen the hypothesis to $T(n)\le cn - d'$:
$T(n) \le 2(c(n/2)-d') + d = cn - 2d' + d \le cn - d'$ if $d'\ge d$. ✓

> [!warning] Classic pitfall
> Proving $T(n)\le cn$ by writing "$T(n)\le cn + n = O(n)$" is **wrong**. You must prove the *exact form* of the inductive hypothesis, $T(n)\le cn$, with the **same** constant c.

## Changing variables
> [!tip] Changing variables in plain words
> A square root halves the exponent. So if you write n as $2^m$, where $m = \lg n$, the recursive call on $\sqrt n$ becomes a call on $2^{m/2}$. Define S(m) as $T(2^m)$. The recurrence turns into $S(m) = 2S(m/2) + m$, which has the same shape as merge sort's recurrence. Solve it in terms of m, then put $m = \lg n$ back.

$T(n) = 2T(\sqrt n) + \lg n$. Let $m = \lg n$ and $S(m) = T(2^m)$:
$S(m) = 2S(m/2)+m = O(m\lg m)$, so $T(n) = O(\lg n \lg\lg n)$.

## 2-mark questions
> [!question]- Show $T(n) = T(n-1)+n$ is $O(n^2)$.
> Guess $T(n)\le cn^2$: $T(n)\le c(n-1)^2+n = cn^2 - 2cn + c + n \le cn^2$ when $-2cn + c + n \le 0$, i.e. for $c \ge 1$ and $n \ge 1$. ∎

> [!question]- Show $T(n)=T(\lceil n/2\rceil)+1$ is $O(\lg n)$.
> Guess $T(n)\le c\lg(n-2)$ (subtracting inside handles the ceiling): $\le c\lg(\lceil n/2\rceil - 2)+1 \le c\lg(n/2 - 1) + 1 = c\lg(n-2) - c + 1 \le c\lg(n-2)$ for $c\ge1$.

> [!question]- Why does the substitution proof of $T(n)=4T(n/2)+n \le cn^2$ fail and how do you fix it?
> $4c(n/2)^2+n = cn^2+n \not\le cn^2$. Fix: guess $T(n)\le cn^2 - dn$. Then $4(c n^2/4 - dn/2)+n = cn^2 -2dn + n \le cn^2 - dn$ when $d\ge1$.
