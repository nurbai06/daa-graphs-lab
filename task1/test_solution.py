from solution import Solution


def g(rows):
    """Helper: turn ["110", "011"] into a grid of strings."""
    return [list(row) for row in rows]


tests = [
    ("LeetCode example 1", g(["11110", "11010", "11000", "00000"]), 1),
    ("LeetCode example 2", g(["11000", "11000", "00100", "00011"]), 3),
    ("Trace example from README", g(["1100", "0100", "0011", "0001"]), 2),
    ("All water", g(["000", "000"]), 0),
    ("Single large island", g(["111", "111", "111"]), 1),
    ("Only diagonal neighbors", g(["10", "01"]), 2),
    ("Checkerboard 4x4", g(["1010", "0101", "1010", "0101"]), 8),
    ("Single land cell", g(["1"]), 1),
    ("Single water cell", g(["0"]), 0),
    ("300x300 all land (no recursion error)", [["1"] * 300 for _ in range(300)], 1),
]

for name, grid, expected in tests:
    result = Solution().numIslands(grid)
    status = "OK  " if result == expected else "FAIL"
    print(f"{status} {name}: got {result}, expected {expected}")
    assert result == expected
print("All Task 1 tests passed.")
