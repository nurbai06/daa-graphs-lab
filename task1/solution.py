# LeetCode 200. Number of Islands
# Approach: BFS on the grid (the grid itself is the graph).
from collections import deque
from typing import List


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0

        rows, cols = len(grid), len(grid[0])
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))  # down, up, right, left
        islands = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":          # found a new island
                    islands += 1
                    grid[r][c] = "0"           # mark as visited
                    queue = deque([(r, c)])

                    while queue:
                        cr, cc = queue.popleft()
                        for dr, dc in directions:
                            nr, nc = cr + dr, cc + dc
                            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                                grid[nr][nc] = "0"   # mark when we push, so no duplicates
                                queue.append((nr, nc))

        return islands
