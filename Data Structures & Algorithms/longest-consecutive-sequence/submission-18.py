class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sequence_starters = []
        longest = 0
        nums_set = set(nums)
        for num in nums:
            if (num-1) not in nums_set:
                sequence_starters.append(num)
        for i in range(len(sequence_starters)):
            length = 0
            j = sequence_starters[i]
            while j in nums_set:
                length +=1
                j += 1
            longest = max(length,longest)
        return longest
                
            


        