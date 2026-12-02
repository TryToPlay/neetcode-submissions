class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans: dict[tuple[int], list[str]] = {}
        for s in strs:
            key = self.getKey(s)
            if key not in ans:
                ans[key] = []
            ans[key].append(s)

        return [value for value in ans.values()]

    def getKey(self, s: str) -> tuple[int]:
        ans = [0] * 26
        for ch in s:
            ans[ord(ch) - ord('a')] += 1
        return tuple(ans)