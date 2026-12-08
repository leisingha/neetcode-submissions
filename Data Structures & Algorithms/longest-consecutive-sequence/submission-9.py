class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        max = 0
        for i in numSet:
            temp = 0
            if  (i-1) not in numSet:
                temp = 1
                while (i+1) in numSet:
                    temp+=1
                    i+=1
            if temp > max:
                max = temp
        return max

        