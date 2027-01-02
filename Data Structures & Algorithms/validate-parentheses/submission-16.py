class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {
            ')':'(',
            '}':'{',
            ']':'['
        }
        stack = []

        for pair in s:
            if pair in pairs:
                if not stack or stack[-1]!=pairs[pair]:
                    return False
                else:
                    stack.pop()
            else:
                stack.append(pair)
        
        return len(stack)==0