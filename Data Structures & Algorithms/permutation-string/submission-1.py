class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        m = len(s1)
        n = len(s2)
        charCount = Counter(s1)
        uniqueChar = len(charCount)
        
        l = 0
        for r in range(n):
            # expand window
            if s2[r] in charCount:
                charCount[s2[r]] -= 1
                
            # shrink window
            if r - l + 1 > m:
                if s2[l] in charCount:
                    charCount[s2[l]] += 1
                    
                    if charCount[s2[l]] != 0:
                        uniqueChar += 1
                l += 1
            
            if not any(charCount.values()):
                return True
            
        return False