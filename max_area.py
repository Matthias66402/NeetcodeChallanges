class Solution:
    def maxArea(self, heights: List[int]) -> int:
        first, second = 0, len(heights)-1
        max_area = 0
        while first < second:
            width = second-first
            height = min(heights[first], heights[second])
            max_area = max(max_area,width*height)
            if heights[first] < heights[second]:
                first = first+1
            else:
                second = second-1
        return max_area

heights = [1, 7, 2, 5, 4, 7, 3, 6]
result = Solution().maxArea(heights)
print(result)