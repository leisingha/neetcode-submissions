class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sequence_starters = []
        num_set = set(nums)
        max_length = 0

        for num in num_set:
            if (num-1) not in num_set:
                sequence_starters.append(num)
        
        for starters in sequence_starters:
            length = 0
            while (starters) in num_set:
                length +=1
                starters += 1
            max_length = max(length, max_length)
        
        return max_length
        



                
            


        