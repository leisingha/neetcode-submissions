class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sequence_starters = []
        numset = set(nums)
        
        for num in numset:
            if num-1 not in numset:
                sequence_starters.append(num)
        
        maxlength = 0

        for starters in sequence_starters:
            length = 1
            while (starters + 1) in numset:
                length +=1
                starters += 1
            maxlength = max(maxlength, length)
        
        return maxlength
            


                
            


        