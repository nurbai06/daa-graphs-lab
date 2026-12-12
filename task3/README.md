# Task 3 — Course Schedule (LeetCode 207)

## 1. Problem link and summary

Problem: https://leetcode.com/problems/course-schedule/

There are `numCourses` courses, numbered `0 … numCourses-1`.
A pair `[a, b]` means: **to take course a, you must first finish course b**.
We must say if it is possible to finish **all** courses (`true` or `false`).

## 2. Graph model

- **Vertex** = a course.
- **Edge** = a prerequisite. If course **b** is required before course **a**, I draw **b → a**
  ("b comes first, then a"). So for the pair `[a, b]` the edge is `b → a`.
- **In-degree** of a course = how many prerequisites it still has (how many arrows come into it).

All courses can be finished **if and only if** this directed graph has **no cycle**.

**Possible schedule** — 4 courses, prerequisites `[[1,0],[2,0],[3,1],[3,2]]`:

```mermaid
graph LR
    C0((0)) --> C1((1))
    C0 --> C2((2))
    C1 --> C3((3))
    C2 --> C3
```

**Impossible schedule** — 4 courses, prerequisites `[[1,0],[2,1],[3,2],[1,3]]` (cycle 1 → 2 → 3 → 1):

```mermaid
graph LR
    C0((0)) --> C1((1))
    C1 --> C2((2))
    C2 --> C3((3))
    C3 --> C1
```

## 3. Chosen algorithm and why it fits

I use **Kahn's algorithm** (BFS with in-degrees). It works like a real student planning courses:

1. Build the graph (`graph[b]` = list of courses that need b) and count the in-degree of every course.
2. Put every course with in-degree `0` (no prerequisites) into the queue — these can be taken right now.
3. While the queue is not empty:
   - take a course out and "take" it (`taken += 1`);
   - for every course that needs it, decrease its in-degree by 1 (one prerequisite is done);
   - if that in-degree becomes `0`, all its prerequisites are done → put it into the queue.
4. If `taken == numCourses` → `true`. Otherwise some courses never got in-degree 0 → there is a cycle → `false`.

**Alternative I considered:** DFS with 3 states (not visited / visiting / done). If DFS reaches a course that is in the "visiting" state, there is a cycle. It is also correct, but I chose Kahn's algorithm because it has no recursion and its trace (in-degrees + queue) is easy to follow.

Code: [`solution.py`](solution.py)

## 4. Step-by-step worked trace

### Acyclic example (answer `true`)

Edges: 0→1, 0→2, 1→3, 2→3. Start: in-degree = `[0, 1, 1, 2]`, queue = `[0]`.

| Step | Pop | taken | In-degree after (courses 0,1,2,3) | Queue after |
|------|-----|-------|-----------------------------------|-------------|
| start | — | 0 | [0, 1, 1, 2] | [0] |
| 1 | 0 | 1 | [0, **0**, **0**, 2] → push 1 and 2 | [1, 2] |
| 2 | 1 | 2 | [0, 0, 0, **1**] | [2] |
| 3 | 2 | 3 | [0, 0, 0, **0**] → push 3 | [3] |
| 4 | 3 | 4 | [0, 0, 0, 0] | [ ] |

Queue is empty, `taken = 4 = numCourses` → **true**. A valid order is 0, 1, 2, 3.

### Cyclic example (answer `false`)

Edges: 0→1, 1→2, 2→3, 3→1. Start: in-degree = `[0, 2, 1, 1]`, queue = `[0]`.

| Step | Pop | taken | In-degree after (courses 0,1,2,3) | Queue after |
|------|-----|-------|-----------------------------------|-------------|
| start | — | 0 | [0, 2, 1, 1] | [0] |
| 1 | 0 | 1 | [0, **1**, 1, 1] — course 1 still needs course 3 | [ ] |

**The cycle is detected here:** the queue is empty, but `taken = 1 < 4`.
Courses 1, 2 and 3 each still have in-degree 1, and each one is waiting for another course in the same cycle.
→ **false**.

## 5. Correctness explanation

**Why a cycle makes it impossible.** Look at the cycle 1 → 2 → 3 → 1. To take 2 you need 1 first; to take 3 you need 2; to take 1 you need 3. So whichever course of the cycle you want to take first, you need another cycle course before it. Nobody can be the first → none of them can ever be taken.

**Why Kahn's algorithm is correct.**

- A course goes into the queue only when its in-degree is 0, which means **all** its prerequisites are already taken. So the order in which we take courses is always valid.
- If there is a cycle, every course in the cycle always has at least one unfinished prerequisite inside the cycle, so its in-degree never becomes 0. It never enters the queue → `taken < numCourses` → `false`.
- If there is no cycle, among the courses not yet taken there is always at least one with in-degree 0 (in a graph without cycles you can always find a vertex with no incoming arrows from the remaining vertices). So the algorithm never gets stuck and takes all courses → `true`.

## 6. Time and space complexity

Let **V** = `numCourses`, **E** = number of prerequisites.

- **Time: O(V + E).** Building the graph: O(V + E). Each course enters the queue at most once (O(V)), and each edge is looked at exactly once when we decrease an in-degree (O(E)).
- **Auxiliary space: O(V + E).** Adjacency list O(V + E), in-degree array O(V), queue O(V).

## 7. Edge cases and tests

Run: `python task3/test_solution.py`

| Test | Input | Expected |
|------|-------|----------|
| LeetCode example 1 | `2, [[1,0]]` | true |
| LeetCode example 2 (2-cycle) | `2, [[1,0],[0,1]]` | false |
| **Acyclic trace example** | `4, [[1,0],[2,0],[3,1],[3,2]]` | true |
| **Cyclic trace example** | `4, [[1,0],[2,1],[3,2],[1,3]]` | false |
| No prerequisites | `3, []` | true |
| Self-loop (course needs itself) | `1, [[0,0]]` | false |
| Two separate parts, one has a cycle | `5, [[1,0],[3,2],[4,3],[2,4]]` | false |
| Long chain | `5, [[1,0],[2,1],[3,2],[4,3]]` | true |

All tests pass.

## 8. LeetCode Accepted evidence and video

- LeetCode result: **Accepted** (Python3, submitted 12 Dec 2026)
- Submission link: https://leetcode.com/submissions/detail/2215584337/
  (my submissions list for this problem: https://leetcode.com/problems/course-schedule/submissions/2215584337/)
- Screen-sharing video (3–5 min): VIDEO_LINK_HERE

---
*References: LeetCode problem page, Python `collections.deque` docs. AI assistance: Claude (Anthropic) helped prepare the code and explanation; I tested and understand it.*
