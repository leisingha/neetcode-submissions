class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        length_max = 0
        lpointer = 0
        for rpointer in range(len(s)):
            count[s[rpointer]] = 1 + count.get(s[rpointer], 0)

            while (rpointer-lpointer+1) - max(count.values()) > k:
                count[s[lpointer]] -= 1
                lpointer += 1
            length_max = max(length_max, rpointer-lpointer+1)
            
        return length_max