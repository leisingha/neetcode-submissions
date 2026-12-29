class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {
            ')':'(',
            ']':'[',
            '}':'{'
        }
        stack = []
        for bracket in s:
            if bracket in pairs:
                if not stack or stack[-1]!=pairs[bracket]:
                    return False
                else:
                    stack.pop()
            else:
                stack.append(bracket)

        return len(stack)==0


        