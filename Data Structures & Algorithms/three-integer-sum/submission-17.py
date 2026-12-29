class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        numsSorted = sorted(nums)
        result = []
        for i in range(len(numsSorted)):
            if i>0 and numsSorted[i]==numsSorted[i-1]:
                continue
            target = -numsSorted[i]
            j = i+1
            k = len(numsSorted)-1
            while j<k:
                if numsSorted[j] + numsSorted[k] == target:
                    result.append([numsSorted[i],numsSorted[j],numsSorted[k]])
                    j+=1
                    k-=1
                    while j<k and numsSorted[j]==numsSorted[j-1]:
                        j+=1
                elif numsSorted[j] + numsSorted[k] < target:
                    j+=1
                else:
                    k-=1
        return result
                
