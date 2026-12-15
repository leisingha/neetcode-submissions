class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        left_pointer = 0
        seen = set()
        for right_pointer in range(len(s)):
            while s[right_pointer] in seen:
                seen.remove(s[left_pointer])
                left_pointer += 1
            seen.add(s[right_pointer])
            longest = max(longest, right_pointer - left_pointer + 1)
        return longest



