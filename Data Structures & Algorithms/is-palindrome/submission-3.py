class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = ''
        for ch in s:
            if ch.isalnum():
                clean += ch.lower()
        
        for i, j in zip(range(len(clean)), range(len(clean) - 1, -1, -1)):
            if clean[i] != clean[j]:
                return False
        return True