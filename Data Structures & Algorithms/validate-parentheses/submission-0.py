class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        complement = {
            ')': '(',
            '}': '{',
            ']': '['
        }
        openBrackets = {'(', '{', '['}

        for c in s:
            if c in openBrackets:
                stack.append(c)
            else:
                # no open brackets or mismatch brackets
                if not stack or stack[-1] != complement[c]:
                    return False
                stack.pop()

        return len(stack) == 0