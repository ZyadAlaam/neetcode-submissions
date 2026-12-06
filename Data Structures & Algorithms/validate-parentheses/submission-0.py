class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False
        stack_open = []
        for char in s:
            if char in '{[(':
                stack_open.append(char)
            else:
                if stack_open:
                    temp = stack_open.pop()
                    if char == ']' and temp == '[' or char == ')' and temp == '(' or char == '}' and temp == '{':
                        continue
                return False
        if len(stack_open) == 0:
            return True
        else:
            return False