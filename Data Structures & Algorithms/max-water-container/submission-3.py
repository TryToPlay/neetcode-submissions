class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i: int = 0
        j: int = len(heights) - 1
        maxer: int = 0
        while i < j:
            maxer = max(maxer, (j - i) * min(heights[i], heights[j]))
            if heights[i] < heights[j]:
                i += 1
            else:
                j -= 1
        return maxer