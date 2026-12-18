class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pair = {")": "(", "]": "[", "}": "{"}
        for i in s:
            if i in '({[':
                stack.append(i)
            else:
                if not stack:
                    return False
                top = stack[-1]
                if pair[i] != top:
                    return False
                
                stack.pop()
        return len(stack) == 0
                 


