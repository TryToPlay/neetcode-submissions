class Solution:
    def isPalindrome(self, s: str) -> bool:
        w = ''.join([ch.lower() for ch in s if ch.isalnum()])
        return w == w[::-1]