---
aliases: [BST, Binary-Search-Tree Property, Inorder Tree Walk, INORDER-TREE-WALK, CLRS 12.1]
tags: [daa, ch12]
---
# Binary Search Trees (CLRS 12.1)
Back to [[00 Home]] · Optimal static version: [[Optimal Binary Search Tree]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Store keys so you can search, insert, and delete them quickly, and list them in sorted order.
>
> **Idea.** Every node splits the keys below it. Keys in its left subtree are no bigger than its key. Keys in its right subtree are no smaller. To search, compare with the current node and go left or right, so you walk one path down from the root. The cost is O(h), where h is the height of the tree. h can be as small as about lg n or as large as n − 1 for a chain, so a badly shaped tree is as slow as a list.

Each node has `key`, `left`, `right`, `p` (parent). The root's `p` is NIL.

> [!important] Binary-search-tree property
> Let x be a node. If y is in the **left** subtree of x, then $y.key \le x.key$. If y is in the **right** subtree, then $y.key\ge x.key$.

It applies to the **whole subtree**, not only the children. A common wrong check is to compare a node with its children only.

## How it works, step by step
The inorder walk prints every key in sorted order. Starting at a node x, it does this:
1. If x is NIL, the subtree is empty. Do nothing.
2. Walk the left subtree of x. This prints all of its keys in sorted order.
3. Print the key of x.
4. Walk the right subtree of x. This prints all of its keys in sorted order.

Every key on the left is no bigger than x.key, and every key on the right is no smaller. So x.key lands between the two groups. The same holds inside each subtree, so the whole output is sorted.

## Tree walks
```
INORDER-TREE-WALK(x)
  if x != NIL
      INORDER-TREE-WALK(x.left)
      print x.key
      INORDER-TREE-WALK(x.right)
```
- **Inorder** (left, root, right) prints the keys in **sorted order**.
- **Preorder:** root, left, right. **Postorder:** left, right, root.

**Reading the pseudocode**
- `x` is the root of the subtree to walk. Pass the root of the whole tree to print every key.
- `if x != NIL` stops the recursion at an empty subtree. NIL means "no node".
- `print x.key` sits between the two recursive calls. Put it before both calls and you get preorder. Put it after both and you get postorder.

> [!tip] Theorem 12.1 in plain words
> The walk visits each node once and does a constant amount of work there. It also makes one call on each empty (NIL) child, and an n-node tree has only n + 1 of those. So the time grows in proportion to n. In the proof, c is the cost of a call on an empty subtree, d is the extra cost at a node, and k is the number of nodes in the left subtree.

> [!important] Theorem 12.1
> If x is the root of an n-node subtree, INORDER-TREE-WALK(x) takes $\Theta(n)$ time.
> *Proof:* $T(0)=c$. For $n>0$ with k nodes on the left, $T(n)\le T(k)+T(n-k-1)+d$. Substitution with $T(n) \le (c+d)n + c$ works. $\Omega(n)$ because every node is visited.

## Operations (12.2–12.3, for context)
SEARCH, MINIMUM (go left), MAXIMUM (go right), SUCCESSOR, PREDECESSOR, INSERT and DELETE all take $O(h)$, where h is the height.
- Best/balanced: $h=\Theta(\lg n)$. Worst (a chain from inserting sorted keys): $h = n-1$.

## 2-mark questions
> [!question]- Difference between the BST property and the min-heap property? Can a min-heap print keys in sorted order in O(n)?
> Heap: a parent is ≤ both children, but nothing relates left and right. BST: left subtree ≤ node ≤ right subtree. A heap **cannot** print sorted in $O(n)$. If it could, we'd have an $O(n)$ comparison sort (build the heap in $O(n)$, then print), contradicting the $\Omega(n\lg n)$ lower bound.

> [!question]- Which walk gives sorted order, and how long does it take?
> Inorder, $\Theta(n)$.

> [!question]- Draw BSTs of height 2, 3, 4, 5, 6 on keys {1, 4, 5, 10, 16, 17, 21}.
> Height 2: root 10, children 4 and 17, leaves 1, 5, 16, 21. Height 6: the chain 1→4→5→10→16→17→21 (each node is the right child of the previous one). The others are in between.

> [!question]- Given preorder 8 3 1 6 4 7 10 14 13, what is the postorder?
> Rebuild the tree: root 8, left {3,1,6,4,7}, right {10,14,13}. Postorder: 1 4 7 6 3 13 14 10 8.
