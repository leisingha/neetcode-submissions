class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sequence_starters = []
        num_set = set(nums)
        for num in num_set:
            if (num-1) not in num_set:
                sequence_starters.append(num)
        num_sorted = sorted(nums)
        longest = 0
        for starter in sequence_starters:
            length = 0
            while (starter + length) in num_set:
                length += 1
            if length > longest:
                longest = length
        return longest
            


        