class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count: dict[int, int] = {}
        for num in nums:
            if num not in count:
                count[num] = 0
            count[num] += 1
        return [num[0] for num in sorted(list(count.items()), key=lambda x: x[1], reverse=True)[:k]]