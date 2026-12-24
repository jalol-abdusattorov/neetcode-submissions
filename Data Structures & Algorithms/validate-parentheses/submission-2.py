class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        hashmap = {")": "(", "]": "[", "}": "{"}

        if s[0] in hashmap:
            return False

        for i in s:
            if i not in hashmap:
                stack.append(i)
                continue

            if stack and hashmap[i] == stack[-1]:
                stack.pop()
            else:
                return False
        
        return False if stack else True