class Solution:
    def hammingWeight(self, n: int) -> int:
        count: int = 0
        while n > 0:
            n &= (n - 1)
            count += 1
        return count