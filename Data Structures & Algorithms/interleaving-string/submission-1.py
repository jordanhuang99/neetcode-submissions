from functools import cache

class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m = len(s1)
        n = len(s2)
        o = len(s3)

        @cache
        def dfs(i, j):
            # reached end of either string
            if i == m:
                return s2[j:] == s3[i + j:]
            elif j == n:
                return s1[i:] == s3[i + j:]
            
            # three possibilities: both match or either match 
            if s1[i] == s3[i + j] and s2[j] == s3[i + j]:
                return dfs(i + 1, j) or dfs(i, j + 1)
            elif s1[i] == s3[i + j]:
                return dfs(i + 1, j)
            elif s2[j] == s3[i + j]:
                return dfs(i, j + 1)
            
            return False

        if m + n != o:
            return False
        return dfs(0, 0)