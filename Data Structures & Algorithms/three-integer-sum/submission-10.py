class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums_sorted = sorted(nums)
        result = []
        for i in range(len(nums_sorted)):
            if i>0 and nums_sorted[i]==nums_sorted[i-1]:
                continue
            j = i+1
            k = len(nums_sorted)-1
            target = -(nums_sorted[i])
            while(j<k):
                total = nums_sorted[j]+nums_sorted[k]
                if total == target:
                    result.append([nums_sorted[i], nums_sorted[j], nums_sorted[k]])
                    j+=1
                    k-=1
                    while j<k and nums_sorted[j]==nums_sorted[j-1]:
                        j+=1
                elif total > target:
                    k-=1
                else:
                    j+=1
        return result


            



        