class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for string in strs:
            n = len(string)
            res.append(f"{n}#{string}")
        return "".join(res)


    def decode(self, s: str) -> List[str]:
        res = []
        n = len(s)
        i = 0
        while i < n:
            j = i
            while s[j] != '#':
                j += 1
        
            leng = int(s[i:j])
            res.append(s[j+1: j + leng + 1])
            i = j + leng + 1
        
        return res


