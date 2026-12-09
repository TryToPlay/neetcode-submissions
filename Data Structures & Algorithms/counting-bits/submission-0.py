class Solution:
    def countBits(self, n: int) -> List[int]:
        return [self.hammingWeight(i) for i in range(n + 1)]

    def hammingWeight(self, n: int) -> int:
        n = n - ((n >> 1) & 0x55555555)
        n = (n & 0x33333333) + ((n >> 2) & 0x33333333)
        n = (n + (n >> 4)) & 0x0F0F0F0F
        return ((n * 0x01010101) & 0xFFFFFFFF) >> 24