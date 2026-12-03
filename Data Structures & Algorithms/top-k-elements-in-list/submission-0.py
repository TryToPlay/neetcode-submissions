class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            if num not in count:
                count[num] = 0
            count[num] += 1
        nums = list(count.items())
        nums.sort(key=lambda x: x[1], reverse=True)
        return [num[0] for num in nums[:k]]