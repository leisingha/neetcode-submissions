class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sort_nums = sorted(nums)
        results = []
        for i in range(len(sort_nums)):
            j = i+1
            k = len(sort_nums)-1
            target = -sort_nums[i]
            while j < k:
                if sort_nums[j] + sort_nums[k] == target:
                    if sorted([sort_nums[i], sort_nums[j], sort_nums[k]]) not in results:
                        results.append(sorted([sort_nums[i], sort_nums[j], sort_nums[k]]))
                    j += 1
                    k -= 1
                if sort_nums[j] + sort_nums[k] > target:
                    k -= 1
                if sort_nums[j] + sort_nums[k] < target:
                    j += 1
        return results


        