class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sort_nums = sorted(nums)
        results = []
        for i in range(len(sort_nums)):
            if i > 0 and sort_nums[i]==sort_nums[i-1]:
                continue
            j = i+1
            k = len(sort_nums)-1
            target = -sort_nums[i]
            while j < k:
                total = sort_nums[j] + sort_nums[k]
                if total == target:                  
                    results.append(([sort_nums[i], sort_nums[j], sort_nums[k]]))
                    j += 1
                    k -= 1
                    while j < k and sort_nums[j]==sort_nums[j-1]:
                        j+=1
                elif total > target:
                    k -= 1
                else:
                    j += 1
        return results


        