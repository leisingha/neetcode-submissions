class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        result = 0
        left_pointer = 0
        for right_pointer in range(len(s)):
            count[s[right_pointer]] = 1 + count.get(s[right_pointer], 0)
            if (right_pointer - left_pointer + 1) - max(count.values()) > k:
                count[s[left_pointer]] -= 1
                left_pointer += 1
            result = max(result, right_pointer - left_pointer + 1)
        return result