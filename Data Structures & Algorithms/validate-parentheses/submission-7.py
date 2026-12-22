class Solution:
    def isValid(self, s: str) -> bool:
        d = {"]":"[", ")": "(", "}": "{"}

        stack = []
        for char in s:
            if len(stack) == 0 and char in d:
                return False
            if char not in d:
                stack.append(char)
            elif stack[len(stack) - 1] != d[char]:
                return False
            else:
                stack.pop()

        if len(stack) > 0:
            return False
        return True
