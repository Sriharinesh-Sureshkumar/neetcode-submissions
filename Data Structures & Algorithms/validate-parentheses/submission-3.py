class Solution:
    def isValid(self, s: str) -> bool:
        if not s:
            return True
        stack = []
        d = {'{' : '}', '[' : ']', '(' : ')'}
        for i in s:
            if i in ['{', '(', '[']:
                stack.append(i)
            else:
                if not stack:
                    return False
                x = stack.pop()
                if d[x] != i:
                    return False
        return True if not stack else False