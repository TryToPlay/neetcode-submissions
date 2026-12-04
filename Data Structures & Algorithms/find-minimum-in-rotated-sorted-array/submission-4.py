class Solution:
    def findMin(self, nums: List[int]) -> int:
        lo: int = 0
        hi: int = len(nums) - 1
        while lo <= hi:
            if nums[lo] <= nums[hi]:
                return nums[lo]
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        return nums[lo]