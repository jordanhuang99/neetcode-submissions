class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # dp[i] = whether first i characters can be segmented into dictionary words
        n = len(s)
        dp = [False] * (n + 1)
        dp[0] = True
        wordSet = set(wordDict)
        
        # extending a previously valid prefix with one dictionary word
        for i in range(1, n + 1):
            for j in range(i - 1, -1, -1):
                if dp[j] and s[j:i] in wordSet:
                    dp[i] = True
                    break

        return dp[n]