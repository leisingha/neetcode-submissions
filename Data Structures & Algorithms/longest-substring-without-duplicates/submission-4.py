class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        lpointer = 0
        window = set()
        for rpointer in range(len(s)):
            while s[rpointer] in window:
                window.remove(s[lpointer])
                lpointer +=1
            window.add(s[rpointer])
            longest = max(longest, len(window))
        return longest
        
