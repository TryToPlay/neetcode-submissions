class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if nums[0] < nums[-1]:
            return self.binarySearch(nums, 0, len(nums) - 1, target)

        lo: int = 0
        hi: int = len(nums) - 1
        while lo <= hi:
            if nums[lo] <= nums[hi]:
                break
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        
        if nums[lo] == target:
            return lo
        if nums[0] <= target:
            return self.binarySearch(nums, 0, lo - 1, target)
        return self.binarySearch(nums, lo, len(nums) - 1, target)

    def binarySearch(self, arr: list[int], lo: int, hi: int, x: int) -> int:
        while lo <= hi:
            mid = lo + (hi - lo) // 2
            if arr[mid] == x:
                return mid
            if arr[mid] < x:
                lo = mid + 1
            else:
                hi = mid - 1
        return -1