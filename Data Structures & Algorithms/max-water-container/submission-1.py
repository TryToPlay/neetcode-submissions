class Solution:
    def maxArea(self, heights: List[int]) -> int:
        return self.util(heights, 0, len(heights) - 1, 0)
        
    def util(self, heights: list[int], i: int, j: int, maxer: int) -> int:
        while i < j:
            maxer = max(maxer, (j - i) * min(heights[i], heights[j]))
            if heights[i] < heights[j]:
                i += 1
            else:
                j -= 1
        return maxer