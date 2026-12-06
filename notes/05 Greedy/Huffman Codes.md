---
aliases: [Huffman, Huffman Coding, Prefix Code, Prefix-free Code, HUFFMAN, CLRS 15.3]
tags: [daa, ch15, high-yield]
---
# Huffman Codes (CLRS 15.3)
Back to [[00 Home]] · Technique: [[Greedy Algorithms]] · Symbols: [[Notation]]

> [!abstract] The idea in plain words
> **Problem.** Store a file of characters in as few bits as possible. Each character gets a codeword made of 0s and 1s. No codeword may be the start of another codeword, so you can decode the bits from left to right without separators.
>
> **Idea.** Give frequent characters short codewords and rare characters long ones. Build the code tree from the bottom up. Take the two least frequent characters, join them under a new node whose frequency is their sum, and treat that node as one character. Repeat until one tree is left. Some best tree always has the two rarest characters side by side at the deepest level, so joining them first is safe.

Compress data with **variable-length prefix codes**: frequent characters get short codewords.

> [!tip] The tree and the cost in plain words
> Each codeword is a path from the root of a binary tree down to a leaf. Going left adds a 0 and going right adds a 1. Every character sits at a leaf, so no codeword can be the start of another. The length of a character's codeword equals its depth in the tree, $d_T(c)$. `c.freq` is how many times character c appears in the file. Each character costs `c.freq` times $d_T(c)$ bits, and $B(T)$ is the total over all characters.

- **Prefix code:** no codeword is a prefix of another, so decoding is unambiguous.
- The code is a **full binary tree** (every internal node has 2 children); an optimal code always is. Left = 0, right = 1.
- **Cost:** $B(T) = \sum_{c\in C} c.freq \cdot d_T(c)$ bits, where $d_T(c)$ = depth = codeword length.

## How it works, step by step
1. Make one node for each character, labelled with its frequency. Put all the nodes in a min-priority queue Q, so the smallest frequency comes out first.
2. Remove the two nodes with the smallest frequencies. Call them x and y.
3. Make a new node z with x as its left child and y as its right child. Give z the frequency of x plus the frequency of y.
4. Put z back into Q.
5. Repeat steps 2 to 4 until Q holds one node. That node is the root of the code tree.
6. Read each character's codeword off the path from the root to its leaf. Each step left adds a 0, and each step right adds a 1.

## Algorithm
```
HUFFMAN(C)
  n = |C|
  Q = C                          // min-priority queue keyed on freq
  for i = 1 to n - 1
      allocate new node z
      x = EXTRACT-MIN(Q);  y = EXTRACT-MIN(Q)
      z.left = x;  z.right = y
      z.freq = x.freq + y.freq
      INSERT(Q, z)
  return EXTRACT-MIN(Q)          // root
```
**Reading the pseudocode**
- `C` is the set of characters, each with a frequency `c.freq`. `n = |C|` is the number of characters.
- `Q = C` builds a min-priority queue that holds every character, keyed on `freq`.
- The loop runs $n-1$ times. Each pass turns two nodes into one, so after $n-1$ passes one node is left.
- `EXTRACT-MIN(Q)` removes the node with the smallest frequency. The two calls give the two rarest nodes, x and y.
- `z` is a new internal node. Its children are x and y, and `z.freq` is their combined frequency.
- `INSERT(Q, z)` puts the merged node back, so a later pass can merge it again.
- The final `EXTRACT-MIN(Q)` returns the only node left, which is the root of the tree.

**$O(n\lg n)$** with a binary heap ($n-1$ merges, each $O(\lg n)$).

## Correctness
> [!tip] The proof in plain words
> Two facts make the greedy merge safe. First, the two rarest characters x and y can sit side by side at the deepest level of some best tree. If a best tree puts other characters there, you can swap x and y down into those spots. The rarer characters then get the longer codewords, so the cost does not go up. Second, once you merge x and y into z, what is left is the same problem with one fewer character. Splitting z back into x and y adds exactly x.freq + y.freq bits, one extra bit for each time x or y appears. That amount does not depend on the rest of the tree, so a best tree for the smaller problem gives a best tree for the original one.

- **Lemma 15.2 (greedy choice):** if x, y have the lowest frequencies, some optimal code has x and y as **sibling leaves at maximum depth**, so their codewords differ only in the last bit. (Exchange: swap them with the deepest siblings a, b. Cost doesn't increase.)
- **Lemma 15.3 (optimal substructure):** replace x, y with a new character z where z.freq = x.freq + y.freq. If T' is optimal for C', then T (T' with z's leaf expanded into x and y) is optimal for C. $B(T) = B(T') + x.freq + y.freq$.

## Worked example (CLRS): a:45 b:13 c:12 d:16 e:9 f:5 (thousands)
| Step | Extract | New node |
|---|---|---|
| 1 | f:5, e:9 | 14 |
| 2 | c:12, b:13 | 25 |
| 3 | 14, d:16 | 30 |
| 4 | 25, 30 | 55 |
| 5 | a:45, 55 | 100 (root) |

```
            100
          0/   \1
        a:45    55
              0/   \1
             25      30
           0/ \1   0/  \1
         c:12 b:13 14   d:16
                  0/ \1
                 f:5  e:9
```
| char | a | b | c | d | e | f |
|---|---|---|---|---|---|---|
| code | 0 | 101 | 100 | 111 | 1101 | 1100 |

**Cost** $=45\cdot1+13\cdot3+12\cdot3+16\cdot3+9\cdot4+5\cdot4 =$ **224** (thousand bits) vs fixed-length 3 bits × 100 = 300. A 25% saving.

**Decoding** 001011101: 0|0|101|1101 = a a b e.

## Practice: A:5 B:9 C:12 D:13 E:16
Merges: 5+9=14, 12+13=25, 14+16=30, 25+30=55. Codes: C=00, D=01, A=100, B=101, E=11. Cost = 2·12 + 2·13 + 3·5 + 3·9 + 2·16 = **124**.

> [!warning] Ties
> Ties can produce different trees (and codes), but every Huffman tree has the **same optimal cost**. In the exam, state your tie-breaking rule.

## 2-mark questions
> [!question]- Why must an optimal prefix code tree be full?
> If an internal node had only one child, you could replace it with that child, shortening some codewords without breaking the prefix property. Then it wasn't optimal.

> [!question]- Complexity of Huffman's algorithm?
> $O(n\lg n)$ with a binary min-heap. $O(n)$ if the frequencies are already sorted (two-queue method).

> [!question]- What's the Huffman code for frequencies that are the first 8 Fibonacci numbers (1 1 2 3 5 8 13 21)?
> A skewed tree: 21:0, 13:10, 8:110, 5:1110, 3:11110, 2:111110, and the two 1s get 1111110 and 1111111. Generally the i-th-smallest gets a codeword of length n−i+1 (the two smallest share length n−1).

> [!question]- Is 0, 01, 11 a prefix code?
> No. 0 is a prefix of 01.
