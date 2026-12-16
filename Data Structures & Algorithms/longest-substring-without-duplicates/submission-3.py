class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        seen = set()
        res = 0
        
        l = 0
        r = 0
        while r < n:
            while s[r] in seen and l < r:
                seen.remove(s[l])
                l += 1

            seen.add(s[r])
            res = max(res, len(seen))            
            r += 1
            

        return res        