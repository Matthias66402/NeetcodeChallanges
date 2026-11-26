from typing import List
from itertools import chain, pairwise

class Solution:
    def isPowerOfTwo(self, sorted_list: List[int]) -> bool:
        for i in range(len(sorted_list)):
            if i > 0 and sorted_list[i - 1][-1] >= sorted_list[i][0]:
                return False
            for j in range(len(sorted_list[i]) - 1):
                next_value = sorted_list[i][j+1]
                if sorted_list[i][j] >= next_value:
                    return False
        return True

class SolutionOptimized:
    def isPowerOfTwo(self, sorted_list: List[List[int]]) -> bool:
        return all(a < b for a, b in pairwise(chain.from_iterable(sorted_list)))

sorted_list = [[1,2,3],[4,5,6],[7,8,9], [10,11,12]]

result = Solution().isPowerOfTwo(sorted_list)
print(result)

result = SolutionOptimized().isPowerOfTwo(sorted_list)
print(result)