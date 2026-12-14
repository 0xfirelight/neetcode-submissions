class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_water = -float('inf')

        i = 0
        j = len(heights) - 1 

        while i < j:
            max_water = max(max_water, (j-i) * min(heights[i], heights[j]))

            if heights[i] < heights[j]:
                i += 1
            else:
                j -= 1

        return max_water

        
