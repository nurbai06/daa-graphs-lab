from solution import Solution

tests = [
    ("LeetCode example 1", [[2, 1, 1], [1, 1, 0], [0, 1, 1]], 4),
    ("LeetCode example 2 (unreachable)", [[2, 1, 1], [0, 1, 1], [1, 0, 1]], -1),
    ("LeetCode example 3 (no fresh)", [[0, 2]], 0),
    ("Trace example from README (2 rotten)", [[2, 1, 1, 0, 1], [1, 1, 0, 1, 1], [0, 1, 1, 1, 2]], 3),
    ("Several rotten, meet in the middle", [[2, 1, 1, 1, 2]], 2),
    ("Empty grid cell only", [[0]], 0),
    ("Fresh but no rotten", [[1]], -1),
    ("Already all rotten", [[2, 2], [2, 2]], 0),
    ("Fresh blocked by empty cells", [[2, 0, 1]], -1),
]

for name, grid, expected in tests:
    result = Solution().orangesRotting(grid)
    status = "OK  " if result == expected else "FAIL"
    print(f"{status} {name}: got {result}, expected {expected}")
    assert result == expected
print("All Task 2 tests passed.")
