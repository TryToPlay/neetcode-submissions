# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        if not pairs:
            return []
        steps: list[list[pairs]] = []
        steps.append(pairs[:])
        i = 1
        while i < len(pairs):
            x = pairs[i]
            j = i
            while j > 0 and pairs[j - 1].key > x.key:
                pairs[j] = pairs[j - 1]
                j -= 1
            pairs[j] = x
            i += 1
            steps.append(pairs[:])
        return steps