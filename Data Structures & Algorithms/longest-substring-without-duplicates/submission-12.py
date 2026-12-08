class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) > 1:
            maxer: int = 1
            l: int = 0
            for r in range(1, len(s)):
                while l <= r and s[r] in s[l:r]:
                    l += 1
                maxer = max(maxer, r - l + 1)
            return maxer
        if s:
            return 1
        return 0