class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        res = set()
        seen = set()
        for i in range(len(s) - 9):
            dna = s[i : i + 10]
            if dna in seen:
                res.add(dna)
            seen.add(dna)
        return list(res)