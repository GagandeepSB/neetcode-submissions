class Solution:
    def encode(self, strs: List[str]) -> str:
        res = []
        for st in strs:
            Len = str(len(st))
            res.append(Len + "#" + st)
        
        return "".join(res)

    def decode(self, s: str) -> List[str]:
        i = 0
        res = []
        
        while i < len(s):
            wordLen = s[i:].split("#")[0]
            start = i + len(wordLen) + 1

            wordLen = int(wordLen)

            end = start + wordLen
            res.append(s[start:end])

            i = end

        return res        