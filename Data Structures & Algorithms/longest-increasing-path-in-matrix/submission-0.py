from functools import cache

class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        @cache
        def dfs(r, c):
            res = 1
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and matrix[r][c] < matrix[nr][nc]:
                    res = max(res, 1 + dfs(nr, nc))
            return res

        m = len(matrix)
        n = len(matrix[0])
        res = 1
        for r in range(m):
            for c in range(n):
                res = max(res, dfs(r, c))
        
        return res