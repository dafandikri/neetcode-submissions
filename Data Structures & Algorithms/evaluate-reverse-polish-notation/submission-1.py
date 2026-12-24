class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token not in ['+', '-', '*', '/']:
                stack.append(token)
            else:
                int2 = int(stack.pop())
                int1 = int(stack.pop())
                if token == '+':
                    stack.append(int1 + int2)
                elif token == '-':
                    stack.append(int1 - int2)
                elif token == '*':
                    stack.append(int1 * int2)
                elif token == '/':
                    stack.append(int1 / int2)
        for num in stack:
            return int(num)