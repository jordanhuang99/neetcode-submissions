class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m = len(s1)
        n = len(s2)
        o = len(s3)

        if m + n != o:
            return False
        
        # dp[i][j] = whether s1[i:] and s2[j:] can interleave to form s3[i+j:]
        dp = [[False] * (n + 1) for _ in range(m + 1)]
        dp[m][n] = True

        for i in range(m, -1, -1):
            for j in range(n, -1, -1):
                # only s1 within bounds, does not modify base case of dp[m][n]
                if i < m and s1[i] == s3[i + j]:
                    dp[i][j] = dp[i + 1][j] or dp[i][j]

                # only s2 within bounds, does not modify base case of dp[m][n]
                if j < n and s2[j] == s3[i + j]:
                    dp[i][j] = dp[i][j + 1] or dp[i][j]

        return dp[0][0]