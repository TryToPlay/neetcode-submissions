class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans: list[list[int]] = []
        nums.sort()
        n: int = len(nums)
        i: int
        j: int
        k: int
        target: int
        for k in range(n - 1):
            if k > 0 and nums[k] == nums[k-1]:
                continue
            i = k + 1
            j = n - 1
            target = -1 * nums[k]
            while i < j:
                sum = nums[i] + nums[j]
                if sum > target:
                    j -= 1
                elif sum < target:
                    i += 1
                else:
                    ans.append([nums[i], nums[j], nums[k]])
                    i += 1
                    j -= 1
                    while i > n and nums[i] == nums[i - 1]:
                        i += 1
                    while j >= 0 and nums[j] == nums[j + 1]:
                        j -= 1
        return ans