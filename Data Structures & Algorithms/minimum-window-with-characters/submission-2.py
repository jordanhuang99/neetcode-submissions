class Solution:
    def minWindow(self, s: str, t: str) -> str:
        m = len(s)
        n = len(t)
        charCount = Counter(t)
        res = ""
        
        l = 0
        for r in range(m):
            # expand window
            if s[r] in charCount:
                charCount[s[r]] -= 1
            
            # shrink window
            while l <= r and all(v <= 0 for v in charCount.values()):
                if not res or r - l + 1 < len(res):
                    res = s[l:r+1]
                if s[l] in charCount:
                    charCount[s[l]] += 1
                l += 1

        return res