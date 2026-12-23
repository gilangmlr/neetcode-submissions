class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closePair = {
            ')': '(',
            '}': '{',
            ']': '['
        }

        for c in s:
            if len(stack) == 0 or c not in closePair:
                stack.append(c)
            elif len(stack) > 0 and stack[-1] != closePair[c]:
                return False
            elif len(stack) > 0:
                stack.pop()
        
        return len(stack) == 0
