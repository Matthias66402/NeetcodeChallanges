from typing import List

class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        result = 0
        if n <= 2:
            return result
        max_left = [0] * n
        max_right = [0] * n
        max_left[0] = height[0]
        for i in range(1, n):
            max_left[i] = max(max_left[i-1], height[i])

        max_right[n - 1] = height[n - 1]
        for i in range(n - 2, -1, -1):
            max_right[i] = max(max_right[i+1], height[i])

        for i in range(n):
            result += min(max_left[i], max_right[i]) - height[i]
        return result


class SolutionAdvanced:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        result = 0
        if n <= 2:
            return result

        left, right = 0, n - 1
        max_left, max_right = height[left], height[right]

        while left < right:
            if max_left < max_right:
                left += 1
                max_left = max(max_left, height[left])
                result += max_left - height[left]
            else:
                right -= 1
                max_right = max(max_right, height[right])
                result += max_right - height[right]

        return result


height =[0, 2, 0, 3, 1, 0, 1, 3, 2, 1]
output = 9

sol = Solution().trap(height)
print(f"amount {sol}")

sola = SolutionAdvanced().trap(height)
print(f"amounta {sola}")