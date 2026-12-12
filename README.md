# DAA Graph Algorithms Lab

**Student:** Baiaman Nurdinov  
**GitHub:** [nurbai06](https://github.com/nurbai06)  
**Language:** Python 3

| Task | LeetCode problem | Folder | Algorithm | Result |
|------|------------------|--------|-----------|--------|
| 1 | [200. Number of Islands](https://leetcode.com/problems/number-of-islands/) | [`task1/`](task1/) | BFS, connected components | [Accepted](https://leetcode.com/submissions/detail/2215583628/) |
| 2 | [994. Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | [`task2/`](task2/) | Multi-source BFS by levels | [Accepted](https://leetcode.com/submissions/detail/2215584031/) |
| 3 | [207. Course Schedule](https://leetcode.com/problems/course-schedule/) | [`task3/`](task3/) | Kahn's algorithm (in-degrees), cycle detection | [Accepted](https://leetcode.com/submissions/detail/2215584337/) |

Each folder contains:

- `solution.py` — the code I submitted to LeetCode
- `test_solution.py` — my local tests (normal cases + edge cases)
- `README.md` — explanation, trace, correctness, complexity, LeetCode Accepted link and video link
- `accepted.jpg` — screenshot of the Accepted result on LeetCode

## How to run the tests

```bash
python task1/test_solution.py
python task2/test_solution.py
python task3/test_solution.py
```

## References

- LeetCode problem statements (links above), Python `collections.deque` docs.
- AI assistance: Claude (Anthropic) was used while preparing this lab.
