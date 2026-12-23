class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []

        for op in operations:
            if op == '+':
                if len(stack) == 0:
                    continue
                elif len(stack) == 1:
                    stack.append(stack[-1])
                else:
                    stack.append(stack[-1] + stack[-2])
            elif op == 'D':
                if len(stack) == 0:
                    continue
                else:
                    stack.append(2 * stack[-1])
            elif op == 'C':
                if len(stack) == 0:
                    continue
                else:
                    stack.pop()
            else:
                stack.append(int(op))
        
        return sum(stack)