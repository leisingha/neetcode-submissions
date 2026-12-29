class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxArea = 0
        i = 0
        j = len(heights)-1

        while i != j:
            area = (j-i)*min(heights[i], heights[j])
            maxArea = max(area, maxArea)
            if heights[i]>heights[j]:
                j-=1
            else:
                i+=1
        
        return maxArea
