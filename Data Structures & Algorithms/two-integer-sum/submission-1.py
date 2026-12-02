class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums = [(i, nums[i]) for i in range(len(nums))]
        nums.sort(key=lambda x: x[1])
        i: int = 0
        j: int = len(nums) - 1
        ans: int
        while True:
            ans = nums[i][1] + nums[j][1]
            if ans > target:
                j -= 1
            elif ans < target:
                i += 1
            else:
                return sorted([nums[i][0], nums[j][0]])