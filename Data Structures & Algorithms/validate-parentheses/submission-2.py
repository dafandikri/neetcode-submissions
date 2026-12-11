class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        dictParentheses = {'[':']', '{':'}', '(':')'}
        for char in s:
            if char in ['[','{','(']:
                stack.append(char)
            elif stack and char == dictParentheses[stack[-1]]:
                stack.pop()
            else:
                return False
        if stack != []:
            return False
        return True