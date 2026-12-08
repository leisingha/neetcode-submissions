class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        seq = []
        for i in numSet:
            if  (i-1) not in numSet:
                seq.append(i)
        longest = 0
        for start in seq:
            length = 1
            while (start+length) in numSet:
                length+=1
            longest = max(length, longest)
        return longest

        