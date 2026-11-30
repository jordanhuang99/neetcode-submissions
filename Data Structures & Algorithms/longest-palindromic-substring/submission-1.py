class Solution:
    def longestPalindrome(self, s: str) -> str:
        def palindrome(l, r):
            while 0 <= l and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            return (l + 1, r - 1)

        resL, resR = 0, 0
        for i in range(len(s)):
            # odd
            newL, newR = palindrome(i, i)
            if newR - newL > resR - resL:
                resL, resR = newL, newR

            # even
            newL, newR = palindrome(i, i + 1)
            if newR - newL > resR - resL:
                resL, resR = newL, newR

        return s[resL:resR+1]