class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        charCount = {}
        mostFreq = 0
        res = 0

        l = 0
        for r in range(len(s)):
            # charCount = updated current window char counts
            charCount[s[r]] = charCount.get(s[r], 0) + 1

            # mostFreq = historical max char freq in a window
            mostFreq = max(mostFreq, charCount[s[r]])
            while (r - l + 1) - mostFreq > k:
                charCount[s[l]] -= 1
                l += 1
            
            res = max(res, r - l + 1)
        
        return res