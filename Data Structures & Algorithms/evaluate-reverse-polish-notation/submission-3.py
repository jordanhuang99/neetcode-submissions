class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        n = len(tokens)
        stack = []
        ops = set(["+", "-", "*", "/"])

        for token in tokens:
            if token not in ops:
                stack.append(int(token))
                continue

            b = int(stack.pop())
            a = int(stack.pop())
            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            else:
                stack.append(int(a / b))


        return stack[-1]