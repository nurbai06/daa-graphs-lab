# Task 1 — Number of Islands (LeetCode 200)

## 1. Problem link and summary

Problem: https://leetcode.com/problems/number-of-islands/

We get a map (a grid) made of `"1"` (land) and `"0"` (water).
Land cells that touch each other **up, down, left or right** belong to the same island.
We must count how many islands there are.

## 2. Graph model

- **Vertex** = one land cell (`"1"`).
- **Edge** = two land cells that are neighbors up / down / left / right.
- **Island** = one connected component of this graph.

So the question "how many islands?" is the same as "how many connected components?".

**I do not build the graph.** There is no adjacency list. The grid already gives me everything:
for a cell `(r, c)` the only possible neighbors are always these 4 cells:

```
          (r-1, c)
(r, c-1)   (r, c)   (r, c+1)
          (r+1, c)
```

When I need the neighbors of a cell, I check these 4 positions: is it inside the grid, and is it `"1"`?
If yes, there is an edge. So edges are found "on the fly", when I need them.

## 3. Chosen algorithm and why it fits

I use **BFS (breadth-first search)** with a queue.

1. Go through every cell, row by row.
2. If the cell is `"1"`, I found a **new island** → `islands += 1`.
3. Start BFS from this cell. BFS visits every land cell connected to it, so it visits the whole island.
4. Every visited cell is changed to `"0"`. This is my "visited" mark, so I don't need an extra visited matrix.
5. When the scan ends, `islands` is the answer.

**Important detail:** I mark a cell as visited **when I put it into the queue**, not when I take it out.
This way the same cell never enters the queue twice.

**Why BFS and not recursive DFS?** DFS is also correct. But in Python recursion has a depth limit.
One island can have 300 × 300 = 90 000 cells, so recursive DFS can crash with `RecursionError`.
BFS uses a normal queue, so it has no such problem.

Code: [`solution.py`](solution.py)

## 4. Step-by-step worked trace

Example grid (4 × 4). It has **two islands**:

```
       c0  c1  c2  c3
  r0 [  1   1   0   0 ]
  r1 [  0   1   0   0 ]
  r2 [  0   0   1   1 ]
  r3 [  0   0   0   1 ]
```

Neighbor order in my code: down, up, right, left.

| Step | What happens | Queue after | Islands |
|------|--------------|-------------|---------|
| 1 | Scan reaches (0,0) = `1` → new island, mark (0,0) | [(0,0)] | 1 |
| 2 | Pop (0,0): down (1,0) water; up outside; right (0,1) land → mark, push; left outside | [(0,1)] | 1 |
| 3 | Pop (0,1): down (1,1) land → mark, push; up outside; right (0,2) water; left (0,0) already visited | [(1,1)] | 1 |
| 4 | Pop (1,1): down (2,1) water; up (0,1) visited; right (1,2) water; left (1,0) water. **(2,2) is diagonal → not checked** | [ ] | 1 |
| 5 | Island A finished. Scan continues: (0,1), (1,1)… are now `0`, so they are skipped | [ ] | 1 |
| 6 | Scan reaches (2,2) = `1` → new island, mark (2,2) | [(2,2)] | 2 |
| 7 | Pop (2,2): down (3,2) water; up (1,2) water; right (2,3) land → mark, push; left (2,1) water | [(2,3)] | 2 |
| 8 | Pop (2,3): down (3,3) land → mark, push; up (1,3) water; right outside; left (2,2) visited | [(3,3)] | 2 |
| 9 | Pop (3,3): no new land neighbors | [ ] | 2 |
| 10 | Scan reaches the end | — | **2** |

Which traversal visited each cell (A = first BFS, B = second BFS, `.` = water):

```
  A  A  .  .
  .  A  .  .
  .  .  B  B
  .  .  .  B
```

Cells (1,1) and (2,2) touch only at a corner. They are **not** connected, so the answer is 2, not 1.

## 5. Correctness explanation

**Why diagonal cells are not connected.** The problem says land connects only horizontally or vertically.
Two diagonal cells touch only at one corner point; they don't share a side. In the code I check only 4 directions, so a diagonal cell is never a neighbor.

**Every island is counted at least once.** The double loop looks at every cell. BFS from another island can never reach this island (there is no edge between different islands), so the first cell of each island is still `"1"` when the scan reaches it → the counter goes up.

**Every island is counted at most once.** When BFS starts from a cell, it visits *all* cells connected to that cell (that is what BFS does: it reaches the whole connected component) and turns them into `"0"`. So when the scan later reaches another cell of the same island, it sees `"0"` and does not count it again.

So every island is counted **exactly once**.

## 6. Time and space complexity

Let **m** = number of rows, **n** = number of columns.

- **Time: O(m · n).** The scan looks at each cell once. Each land cell goes into the queue at most once (we mark it when pushing), and for it we check 4 neighbors — constant work.
- **Auxiliary space: O(m · n) in the worst case.** I don't use a visited matrix (I mark the grid in place). The only extra memory is the BFS queue. In the worst case it can hold many cells, but usually it is much smaller, because it only holds the current "border" of the search.
- Note: my solution changes the input grid. If that is not allowed, I would use a `visited` set instead — still O(m · n) space.

## 7. Edge cases and tests

Run: `python task1/test_solution.py`

| Test | Input | Expected |
|------|-------|----------|
| LeetCode example 1 | one big island | 1 |
| LeetCode example 2 | three islands | 3 |
| Trace example (above) | two islands touching diagonally | 2 |
| **All water** | `["000","000"]` | 0 |
| **Single large island** | 3 × 3 all `1` | 1 |
| Only diagonal neighbors | `["10","01"]` | 2 |
| Checkerboard | 4 × 4 alternating | 8 |
| Single land cell | `["1"]` | 1 |
| Single water cell | `["0"]` | 0 |
| Very large island | 300 × 300 all `1` (checks no recursion problem) | 1 |

All tests pass.

## 8. LeetCode Accepted evidence and video

- LeetCode result: **Accepted** (Python3, submitted 12 Dec 2026)
- Submission link: https://leetcode.com/submissions/detail/2215583628/
  (my submissions list for this problem: https://leetcode.com/problems/number-of-islands/submissions/2215583628/)
- Screen-sharing video (3–5 min): VIDEO_LINK_HERE

---
*References: LeetCode problem page, Python `collections.deque` docs. AI assistance: Claude (Anthropic) helped prepare the code and explanation; I tested and understand it.*
