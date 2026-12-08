class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        charMap = {}
        for cs, ct in zip(s, t):
            charMap[cs] = charMap.get(cs, 0) + 1
            charMap[ct] = charMap.get(ct, 0) - 1

        for val in charMap.values():
            if val != 0:
                return False
        
        return True