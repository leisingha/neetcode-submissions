class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {')': '(', '}':'{', ']':'['}
        stack = []
        for i in range(len(s)):
            if s[i] in pairs:
                if not stack or stack[-1] != pairs[s[i]]:
                    return False
                stack.pop()
            else:
                stack.append(s[i])
        return len(stack)==0





        