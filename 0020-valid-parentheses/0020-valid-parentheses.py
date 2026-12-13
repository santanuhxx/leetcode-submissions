class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        q = {")": "(", "}": "{", "]": "["}

        for i in s:
            if i in q:
               if not stack or stack.pop() != q[i]:
                 return False
            else:
                stack.append(i)
        return not stack