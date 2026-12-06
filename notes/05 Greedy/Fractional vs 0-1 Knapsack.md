---
aliases: [Knapsack, 0-1 Knapsack, Fractional Knapsack, Knapsack Problem]
tags: [daa, ch15]
---
# Fractional vs 0-1 Knapsack (CLRS 15.2)
Back to [[00 Home]] · Part of [[Greedy Algorithms]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** You have a bag that holds a total weight of W, and n items. Item i weighs $w_i$ and is worth $v_i$. Fill the bag to get the most value without going over W. In the 0-1 version, each item goes in whole or not at all. In the fractional version, you may take part of an item and get that fraction of its value.
>
> **Idea.** For the fractional version, rank the items by value per unit of weight, $v_i/w_i$, and take the best-ranked items first. When the next item doesn't fit whole, take the fraction of it that fills the bag. Each unit of space goes to the most valuable material per unit of weight that is left, so no other filling is worth more. The same rule fails for the 0-1 version. A high-ratio item can leave a gap that no whole item fills, so you need [[Dynamic Programming]] instead.
>
> **Picture it.** Fractional items are like gold dust, which you can scoop in any amount. 0-1 items are like gold bars, which you take whole or leave behind.

n items, item i has value $v_i$ and weight $w_i$, and the knapsack has capacity W.
- **0-1 knapsack:** take each item whole or not at all.
- **Fractional knapsack:** you can take fractions of items.

Both have **optimal substructure**. Only fractional has the **greedy-choice property**.

## Fractional: greedy by value per weight $v_i/w_i$
Sort by $v_i/w_i$ in decreasing order and take as much of each item as fits. **$O(n\lg n)$.**

## Example (CLRS): W = 50
| Item | w | v | v/w |
|---|---|---|---|
| 1 | 10 | 60 | 6 |
| 2 | 20 | 100 | 5 |
| 3 | 30 | 120 | 4 |

- **Fractional greedy:** item 1 (10) + item 2 (20) + 20/30 of item 3: $60+100+80 =$ **240** ✅ optimal
- **0-1 greedy by ratio:** items 1+2 = **160** ❌
- **0-1 optimal:** items 2+3 = **220**

Greedy fails for 0-1 because taking items 1 and 2 (the best ratios) leaves 20 units of space empty, and you can't fill the gap with part of an item. To decide you must compare the subproblem with and without the item, which is **DP**: $O(nW)$, pseudo-polynomial.

## 2-mark questions
> [!question]- Why does greedy work for fractional but not 0-1 knapsack?
> In fractional, you can always fill the remaining capacity with the best-ratio item, so the exchange argument works. In 0-1, a high-ratio item can leave unusable space (W = 50 example: greedy 160 < optimal 220).

> [!question]- Complexity of fractional knapsack?
> $O(n\lg n)$ (dominated by sorting by $v_i/w_i$).
