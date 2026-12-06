class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        l = 0
        r = n - 1
        max_water = 0
        while l < r:
            h = min(heights[l],heights[r])
            width = r - l
            area = width * h
            max_water = max(max_water, area)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return max_water


        