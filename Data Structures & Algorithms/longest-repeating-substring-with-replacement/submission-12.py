class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        window = {}
        lpointer = 0
        longest = 0
        for rpointer in range(len(s)):
            window[s[rpointer]] = 1 + window.get(s[rpointer], 0)
            while (rpointer-lpointer+1) - max(window.values()) > k:
                window[s[lpointer]] -= 1
                lpointer += 1
            longest = max(longest, rpointer-lpointer +1)
        return longest
