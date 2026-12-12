# LeetCode 994. Rotting Oranges
# Approach: multi-source BFS, processed level by level (1 level = 1 minute).
from collections import deque
from typing import List


class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        queue = deque()
        fresh = 0

        # Put ALL rotten oranges into the queue before BFS starts.
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1

        if fresh == 0:          # nothing to rot
            return 0

        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))  # down, up, right, left
        minutes = 0

        while queue and fresh > 0:
            # Everything in the queue right now is one "minute" (one BFS level).
            for _ in range(len(queue)):
                r, c = queue.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2      # it rots now
                        fresh -= 1
                        queue.append((nr, nc))
            minutes += 1

        return minutes if fresh == 0 else -1
