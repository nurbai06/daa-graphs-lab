# Task 2 — Rotting Oranges (LeetCode 994)

## 1. Problem link and summary

Problem: https://leetcode.com/problems/rotting-oranges/

Each cell of the grid is:
`0` = empty, `1` = fresh orange, `2` = rotten orange.

Every minute, each rotten orange makes its fresh neighbors (up / down / left / right) rotten.
We must find the **minimum number of minutes** until no fresh orange is left.
If some fresh orange can never become rotten, return **-1**.

## 2. Graph model

- **Vertex** = a cell that has an orange (`1` or `2`). Empty cells are not vertices — rot cannot pass through them.
- **Edge** = two orange cells that are neighbors up / down / left / right.

Like in Task 1, I don't build the graph; I check the 4 neighbors of a cell when I need them.

The minute when an orange rots = its **shortest distance** (number of steps) to the **nearest** rotten orange at the start.
The answer = the **largest** of these distances.

## 3. Chosen algorithm and why it fits

I use **multi-source BFS**, processed **level by level**.

1. Scan the grid once: put **all** rotten oranges into the queue and count the fresh oranges.
2. If there are no fresh oranges → answer is `0`.
3. While the queue is not empty and there are still fresh oranges:
   - Everything that is in the queue right now is one **minute** (one BFS level).
   - Take each of them out, make its fresh neighbors rotten, decrease `fresh`, and put them into the queue (they will spread rot in the next minute).
   - `minutes += 1`.
4. At the end: if `fresh == 0` return `minutes`, otherwise return `-1`.

**Why BFS?** BFS goes in "waves": first all cells at distance 1, then distance 2, and so on. That is exactly how rot spreads — one step per minute.

**Why all rotten oranges go into the queue first?** In real life all rotten oranges spread rot **at the same time**. If I started BFS from only one rotten orange, the time for each cell would be counted from that orange, not from the nearest one, and the answer could be too big. Putting all of them into the queue at the start is like adding one imaginary "super source" connected to every rotten orange.

**Why the `fresh` counter?** It tells me if some fresh orange was never reached (then the answer is `-1`) without scanning the grid again.

Code: [`solution.py`](solution.py)

## 4. Step-by-step worked trace

Example (3 × 5) with **two** rotten oranges at the start, (0,0) and (2,4):

**Minute 0 (start)** — queue = `[(0,0), (2,4)]`, fresh = 10
```
       c0 c1 c2 c3 c4
  r0 [ 2  1  1  0  1 ]
  r1 [ 1  1  0  1  1 ]
  r2 [ 0  1  1  1  2 ]
```

**Minute 1** — (0,0) rots (1,0) and (0,1); (2,4) rots (1,4) and (2,3).
Queue = `[(1,0), (0,1), (1,4), (2,3)]`, fresh = 6
```
  r0 [ 2  2  1  0  1 ]
  r1 [ 2  1  0  1  2 ]
  r2 [ 0  1  1  2  2 ]
```

**Minute 2** — new rotten: (1,1), (0,2), (0,4), (1,3), (2,2).
Queue = `[(1,1), (0,2), (0,4), (1,3), (2,2)]`, fresh = 1
```
  r0 [ 2  2  2  0  2 ]
  r1 [ 2  2  0  2  2 ]
  r2 [ 0  1  2  2  2 ]
```

**Minute 3** — (1,1) rots (2,1). The other cells in the queue have no fresh neighbors.
Queue = `[(2,1)]`, fresh = 0 → stop.
```
  r0 [ 2  2  2  0  2 ]
  r1 [ 2  2  0  2  2 ]
  r2 [ 0  2  2  2  2 ]
```

**Answer: 3.**

"Time map" — the minute when each orange became rotten (`.` = empty):
```
  0  1  2  .  2
  1  2  .  2  1
  .  3  2  1  0
```
Each number is the distance to the nearest starting rotten orange. The biggest number (3) is the answer.

## 5. Correctness explanation

- BFS takes cells out of the queue in order of distance: first distance 0 (the starting rotten oranges), then distance 1, then 2, and so on.
- A fresh orange is made rotten the **first** time BFS reaches it, and BFS reaches every cell first through a **shortest** path. So the minute when an orange rots in my code = its shortest distance to the nearest rotten orange = the real minute it rots.
- It can't rot earlier, because rot moves only one step per minute. So BFS gives the **minimum** time.
- Each level of the loop = one minute, so `minutes` = number of levels = the largest distance.
- If after BFS `fresh > 0`, those oranges have no path of oranges to any rotten one (they are blocked by empty cells or walls), so they will never rot → `-1`.

## 6. Time and space complexity

Let **m** = rows, **n** = columns.

- **Time: O(m · n).** One scan to fill the queue. Each orange goes into the queue at most once (we change it to `2` when we push it), and for it we check 4 neighbors.
- **Auxiliary space: O(m · n)** in the worst case for the queue (for example, if almost all oranges are rotten at the start). The grid is changed in place, so no extra visited matrix.

## 7. Edge cases and tests

Run: `python task2/test_solution.py`

| Test | Input | Expected |
|------|-------|----------|
| LeetCode example 1 | `[[2,1,1],[1,1,0],[0,1,1]]` | 4 |
| **Unreachable fresh orange** | `[[2,1,1],[0,1,1],[1,0,1]]` | -1 |
| **No fresh oranges** | `[[0,2]]` | 0 |
| Trace example (2 rotten at start) | see above | 3 |
| **Several rotten** meet in the middle | `[[2,1,1,1,2]]` | 2 |
| Only an empty cell | `[[0]]` | 0 |
| Fresh but no rotten at all | `[[1]]` | -1 |
| Everything already rotten | `[[2,2],[2,2]]` | 0 |
| Blocked by empty cell | `[[2,0,1]]` | -1 |

All tests pass.

## 8. LeetCode Accepted evidence and video

- LeetCode result: **Accepted** (Python3, submitted 12 Dec 2026)
- Submission link: https://leetcode.com/submissions/detail/2215584031/
  (my submissions list for this problem: https://leetcode.com/problems/rotting-oranges/submissions/2215584031/)
- Screen-sharing video (3–5 min): VIDEO_LINK_HERE

---
*References: LeetCode problem page, Python `collections.deque` docs. AI assistance: Claude (Anthropic) helped prepare the code and explanation; I tested and understand it.*
