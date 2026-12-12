from solution import Solution

tests = [
    ("LeetCode example 1", 2, [[1, 0]], True),
    ("LeetCode example 2 (2-cycle)", 2, [[1, 0], [0, 1]], False),
    ("Acyclic trace example (diamond)", 4, [[1, 0], [2, 0], [3, 1], [3, 2]], True),
    ("Cyclic trace example (1->2->3->1)", 4, [[1, 0], [2, 1], [3, 2], [1, 3]], False),
    ("No prerequisites", 3, [], True),
    ("Self-loop", 1, [[0, 0]], False),
    ("Two separate parts, one has a cycle", 5, [[1, 0], [3, 2], [4, 3], [2, 4]], False),
    ("Long chain", 5, [[1, 0], [2, 1], [3, 2], [4, 3]], True),
]

for name, n, pre, expected in tests:
    result = Solution().canFinish(n, pre)
    status = "OK  " if result == expected else "FAIL"
    print(f"{status} {name}: got {result}, expected {expected}")
    assert result == expected
print("All Task 3 tests passed.")
