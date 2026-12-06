---
aliases: [Stable Matching, Gale-Shapley, GALE-SHAPLEY, Stable-Marriage Problem, Blocking Pair, CLRS 25.2]
tags: [daa, ch25, high-yield]
---
# The Stable-Marriage Problem (CLRS 25.2)
Back to [[00 Home]] · Related: [[Hopcroft-Karp]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** There are n people on each of two sides. Each person ranks everyone on the other side. Pair everyone up so that no two people would both rather be with each other than with their assigned partners. Such a pairing is stable.
>
> **Idea.** One side proposes and the other side responds. Each proposer asks the people on their list in order, best first. A responder holds on to the best offer so far and drops it for a better one. Every engagement is provisional until the algorithm ends, which is why it's called deferred acceptance. Proposers only move down their lists, and responders only trade up. So the process ends, everyone gets a partner, and no unstable pair remains.

**Input:** n "women" and n "men" (a complete bipartite graph). Each person ranks **all** members of the other side, with no ties.

- A **matching** pairs everyone (it's a perfect matching).
- **Blocking pair (unstable pair):** a woman w and a man m who are **not** matched to each other but **both prefer each other** to their current partners.
- **Stable matching:** one with **no blocking pair**.

## How it works, step by step
1. Mark everyone as free.
2. Pick any free proposer p. p proposes to the highest-ranked responder r on p's list that p hasn't proposed to yet.
3. If r is free, p and r become engaged.
4. If r is engaged but prefers p to her current partner, she breaks that engagement. Her old partner becomes free, and p and r become engaged.
5. Otherwise r rejects p, and p stays free.
6. Repeat from step 2 until no proposer is free. Return the engaged pairs.

## Gale-Shapley (deferred acceptance)
```
GALE-SHAPLEY(proposers, responders, rankings)
  everyone starts free
  while some proposer p is free (and hasn't proposed to everyone)
      r = highest-ranked responder on p's list that p hasn't proposed to yet
      if r is free
          (p, r) become engaged
      else if r prefers p to her current partner p'
          r breaks off with p' (p' becomes free); (p, r) become engaged
      else
          r rejects p (p stays free)
  return the engaged pairs
```

**Reading the pseudocode**
- `proposers` and `responders` are the two sides, with n people each. `rankings` holds every person's full preference list.
- Free means not engaged right now.
- The `while` loop picks any free proposer. The order doesn't change the result, as property 5 below says.
- The clause "hasn't proposed to everyone" is a safety check. Property 2 below shows that a free proposer always has someone left to ask.
- `r` is the best responder that p hasn't asked yet. Each proposer asks each responder at most once.
- `p'` ("p prime") is r's current partner. If r trades up to p, then p' becomes free and later proposes to the next responder on his list.
- The last `else` branch is a rejection. Nothing changes, except that p can't ask r again.

CLRS 4e writes it with one side (women) proposing. Many class notes have men propose. It's the same algorithm with the roles swapped. **The proposing side gets the advantage.**

## Properties (all are 2-mark material)

> [!tip] Why it works, in plain words
> Two facts drive the proofs below. A responder, once engaged, stays engaged, and each new partner is someone she likes better. A proposer only moves down his list. So a proposer can't run out of people to ask, because that would need all n responders engaged to other proposers. And no blocking pair can survive. If p prefers r to his final partner, he proposed to r earlier. She turned him down, then or later, for someone she liked more. Her partners only got better after that, so she prefers her final partner to p.
>
> Property 4 uses the term valid partner. Someone is your valid partner if at least one stable matching pairs the two of you.

1. **Terminates** after at most $n^2$ proposals: each proposer proposes to each responder at most once. **Time $O(n^2)$.**
2. **Everyone ends up matched.** A responder, once engaged, stays engaged (she only trades up). If a proposer were left free, he'd have proposed to everyone, so all n responders would be engaged, a contradiction.
3. **The output is stable.** Suppose (p, r) is a blocking pair. p prefers r to his partner, so he proposed to r earlier. r rejected him or later dumped him for someone she prefers, and her partners only improve. So r prefers her final partner to p, a contradiction.
4. **Proposer-optimal:** each proposer gets his **best valid partner** (best among all stable matchings). **Responder-pessimal:** each responder gets her **worst valid partner**.
5. The result is the **same whatever the order** of proposals.
6. Responders' partners only get better over time. Proposers move down their lists.

## Worked example (proposers A, B, C; responders X, Y, Z)
| Proposer | Preferences |
|---|---|
| A | X > Y > Z |
| B | X > Z > Y |
| C | Y > X > Z |

| Responder | Preferences |
|---|---|
| X | B > A > C |
| Y | A > C > B |
| Z | A > B > C |

| Step | Proposal | Result |
|---|---|---|
| 1 | A → X | X free: **(A, X)** |
| 2 | B → X | X prefers B to A: **(B, X)**, A is free |
| 3 | C → Y | Y free: **(C, Y)** |
| 4 | A → Y | Y prefers A to C: **(A, Y)**, C is free |
| 5 | C → X | X prefers B: **rejected** |
| 6 | C → Z | Z free: **(C, Z)** |

**Stable matching: A–Y, B–X, C–Z.**
Check for blocking pairs: A prefers X, but X has B, whom she ranks higher. C prefers Y and X, but both have partners they rank above C. B has his first choice. **Stable** ✓. (Running it with the responders proposing gives the same matching, so here the stable matching is unique.)

## 2-mark questions
> [!question]- Define a blocking pair.
> A pair (w, m), not matched to each other, where w prefers m to her partner **and** m prefers w to his partner.

> [!question]- Maximum number of proposals in Gale-Shapley?
> $n^2$. (A tighter bound is $n^2-n+1$.)

> [!question]- Is the stable matching unique?
> Not in general. GS finds the proposer-optimal one. Running it with the other side proposing finds the responder-optimal one.

> [!question]- Does the stable roommates problem (non-bipartite) always have a stable matching?
> No. Unlike the bipartite stable-marriage case, a stable matching may not exist.
