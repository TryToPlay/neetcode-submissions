class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        i = len(arr) - 1
        maxer = arr[i]
        ans = [-1]
        while i > 0:
            maxer = max(maxer, arr[i])
            ans.insert(0, maxer)
            i -= 1
        return ans