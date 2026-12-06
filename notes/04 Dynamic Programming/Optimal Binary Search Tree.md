---
aliases: [OBST, Optimal BST, OPTIMAL-BST, CLRS 14.5]
tags: [daa, ch14, high-yield]
---
# Optimal Binary Search Trees (CLRS 14.5)
Back to [[00 Home]] · Technique: [[Dynamic Programming]] · Basics: [[Binary Search Tree]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** You know how often each key will be searched for. You also know how often a search will fall between two keys and fail. Build the binary search tree with the smallest expected search cost.
>
> **Idea.** You want frequently searched keys near the root. Putting the most probable key at the root does not always give the best tree, so you try every key as the root. Once you pick root $k_r$, the smaller keys form the left subtree and the larger keys form the right subtree. In a best tree, both subtrees must be best trees for their own keys. So for each range of keys, try every root, add the stored best costs of the two subtrees, and keep the cheapest. Solve small ranges first, so the subtree costs are always ready.

**Input:** sorted keys $k_1<\dots<k_n$ with search probabilities $p_i$, plus $n+1$ **dummy keys** $d_0..d_n$ (unsuccessful searches: $d_i$ represents values between $k_i$ and $k_{i+1}$) with probabilities $q_i$. $\sum p_i + \sum q_i = 1$.

> [!tip] The cost formula in plain words
> A search for a node at depth d looks at d + 1 nodes, because the root has depth 0. Multiply each key's node count by $p_i$, how often that key is searched for. A failed search ends at a dummy key, so do the same for each dummy key $d_i$ with its probability $q_i$. The sum is the expected number of nodes one search looks at. All the probabilities add up to 1, which is why the "+1" parts collapse into a single 1 on the right.

**Goal:** a BST minimising the expected search cost:
$$E[\text{cost}] = \sum_{i=1}^n (\text{depth}(k_i)+1)p_i + \sum_{i=0}^n(\text{depth}(d_i)+1)q_i = 1+\sum \text{depth}(k_i)p_i+\sum \text{depth}(d_i)q_i$$

The optimal tree is **not** necessarily of minimum height, and the root is **not** necessarily the most probable key.

## Recurrence
> [!tip] What each cell means
> $e[i,j]$ is the smallest expected search cost of a subtree that holds keys $k_i$ to $k_j$ and dummy keys $d_{i-1}$ to $d_j$. $w(i,j)$ is the total probability of that subtree, every p and q in the range. Adding one more key $k_j$ and its dummy key $d_j$ to a range adds $p_j + q_j$, which is the second formula for w.
> - When $j = i-1$, the range has no real keys. The subtree is the single dummy leaf $d_{i-1}$, so its cost is $q_{i-1}$.
> - Otherwise, pick a root $k_r$. Keys $k_i$ to $k_{r-1}$ go left, at cost $e[i,r-1]$. Keys $k_{r+1}$ to $k_j$ go right, at cost $e[r+1,j]$. Hanging both subtrees under the root puts every node in them one level deeper, which adds the total probability of each subtree. A search for the root looks at one node, which adds $p_r$. Together that is exactly $w(i,j)$.
>
> You try every r and take the min, because you want the cheapest tree. `root[i,j]` remembers the r that won.

Subproblem: keys $k_i..k_j$ (with dummies $d_{i-1}..d_j$).
$$w(i,j) = \sum_{l=i}^j p_l + \sum_{l=i-1}^j q_l, \qquad w(i,j) = w(i,j-1)+p_j+q_j$$
$$e[i,j] = \begin{cases} q_{i-1} & j = i-1 \text{ (empty: only } d_{i-1})\\ \min\limits_{i\le r\le j}\{e[i,r-1]+e[r+1,j]+w(i,j)\} & i\le j\end{cases}$$
The $+w(i,j)$ is there because choosing root $k_r$ pushes both subtrees one level deeper, adding $w$ of each subtree, and the root itself contributes $p_r$. Together that's exactly $w(i,j)$.

`root[i,j]` stores the best r. Tables: $e[1..n+1, 0..n]$, $w[1..n+1,0..n]$, $root[1..n,1..n]$.

**Time $\Theta(n^3)$, space $\Theta(n^2)$.** (Knuth's trick, $root[i,j-1]\le root[i,j]\le root[i+1,j]$, brings it to $\Theta(n^2)$, which is exercise 14.5-4.)

## Worked example (small, exam size)
$p = (0.3, 0.2, 0.1)$, $q = (0.1, 0.1, 0.1, 0.1)$

**Base:** $e[i,i-1] = 0.1$ for all i.

**Weights:** $w(1,1)=0.1+0.3+0.1=0.5$, $w(2,2)=0.4$, $w(3,3)=0.3$, $w(1,2) = 0.8$, $w(2,3)=0.6$, $w(1,3)=1.0$

**l = 1:** $e[1,1] = 0.1+0.1+0.5 = 0.7$, $e[2,2]=0.6$, $e[3,3]=0.5$

**l = 2:**
- $e[1,2]$: r=1: $0.1+0.6+0.8=1.5$; r=2: $0.7+0.1+0.8=1.6$, so **1.5** (root $k_1$)
- $e[2,3]$: r=2: $0.1+0.5+0.6=1.2$; r=3: $0.6+0.1+0.6=1.3$, so **1.2** (root $k_2$)

**l = 3:** $e[1,3]$: r=1: $0.1+1.2+1.0=2.3$; r=2: $0.7+0.5+1.0=$ **2.2**; r=3: $1.5+0.1+1.0 = 2.6$

**Optimal cost 2.2, root $k_2$**, left child $k_1$, right child $k_3$.

## CLRS textbook example (memorise)
| i | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| $p_i$ | | .15 | .10 | .05 | .10 | .20 |
| $q_i$ | .05 | .10 | .05 | .05 | .05 | .10 |

**Optimal expected cost = 2.75, root = $k_2$.** Structure: $k_2$ has children $k_1$ and $k_5$; $k_5$ has left child $k_4$; $k_4$ has left child $k_3$. Selected entries: e[1,1]=0.45, e[1,2]=0.90, e[2,5]=2.00, e[3,5]=1.30, root[2,5]=4, root[3,5]=5.

## 2-mark questions
> [!question]- Why is $w(i,j)$ added in the recurrence?
> When subtrees become children of root $k_r$, every node in them goes one level deeper. That adds the sum of their probabilities, plus $p_r$ for the root itself, which is $w(i,j)$ in total.

> [!question]- What do dummy keys represent?
> Unsuccessful searches. $d_i$ covers all values strictly between $k_i$ and $k_{i+1}$ ($d_0$: below $k_1$, $d_n$: above $k_n$). They are always the leaves.

> [!question]- Is the most probable key always the root of an OBST?
> No. In the CLRS example $k_5$ (p = 0.20) is the most probable, but the root is $k_2$.

> [!question]- Time complexity of OPTIMAL-BST?
> $\Theta(n^3)$: $\Theta(n^2)$ subproblems × $O(n)$ root choices each.
