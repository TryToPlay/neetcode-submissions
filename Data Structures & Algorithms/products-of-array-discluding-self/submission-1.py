class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n: int = len(nums)
        prefix: list[int] = [0] * n
        suffix: list[int] = [0] * n
        prefix[0] = nums[0]
        suffix[-1] = nums[-1]
        for i in range(1, n):
            prefix[i] = prefix[i - 1] * nums[i]
        for i in reversed(range(n - 1)):
            suffix[i] = suffix[i + 1] * nums[i]
        ans: list[int] = [prefix[i - 1] * suffix[i + 1] for i in range(1, n - 1)]
        ans = [suffix[1]] + ans + [prefix[n - 2]]
        return ans