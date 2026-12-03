class Solution:

    def encode(self, strs: List[str]) -> str:
        ans = ''
        for s in strs:
            if s == '':
                ans += 'π'
            else:
                ans += s
            ans += '∞'
        return ans

    def decode(self, s: str) -> List[str]:
        ans = []
        strs = s.split('∞')
        strs.pop()
        for s in strs:
            if s == 'π':
                ans.append('')
            else:
                ans.append(s)
        return ans