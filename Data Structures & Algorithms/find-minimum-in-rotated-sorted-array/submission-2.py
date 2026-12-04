class Solution:
    def findMin(self, nums: List[int]) -> int:
        if nums[0] < nums[-1]:
            return nums[0]
        i: int = len(nums) - 1
        while nums[i] > nums[i - 1]:
            i -= 1
        return nums[i]