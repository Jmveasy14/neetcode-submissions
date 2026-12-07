class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) -1
        max_area = 0

        while left<right:
            length = right - left
            curr_area = min(heights[left],heights[right]) * length

            if curr_area > max_area:
                max_area = curr_area
            
            elif heights[left] < heights[right]:
                left+=1
            
            else:
                right -=1
        
        return max_area
