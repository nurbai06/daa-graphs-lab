# LeetCode 207. Course Schedule
# Approach: Kahn's algorithm (BFS with in-degrees) to detect a cycle.
from collections import deque
from typing import List


class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]   # graph[b] = courses that need b
        indegree = [0] * numCourses               # how many prerequisites are left

        # [a, b] means "take b before a"  ->  edge b -> a
        for a, b in prerequisites:
            graph[b].append(a)
            indegree[a] += 1

        # Start with all courses that have no prerequisites.
        queue = deque(i for i in range(numCourses) if indegree[i] == 0)
        taken = 0

        while queue:
            course = queue.popleft()
            taken += 1
            for nxt in graph[course]:
                indegree[nxt] -= 1        # one prerequisite of nxt is done
                if indegree[nxt] == 0:    # all prerequisites done -> can take it
                    queue.append(nxt)

        # If some courses were never taken, they are stuck in a cycle.
        return taken == numCourses
