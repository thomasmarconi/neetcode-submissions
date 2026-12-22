class Solution:
    def maxArea(self, heights: List[int]) -> int:
        area = -1
        
        for i in range(len(heights)):
            l, r = i, len(heights) - 1
            while l < r:
                currArea = (r - l) * min(heights[l], heights[r])
                if currArea > area:
                    area = currArea
                r -= 1


        return area