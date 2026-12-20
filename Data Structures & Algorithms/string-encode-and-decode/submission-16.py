class Solution:
    def encode(self, strs: List[str]) -> str:
        for i in range(len(strs)):
            Len = len(strs[i])
            strs[i] = str(Len) + "#" + strs[i]
        

        send = "".join(strs)        
        return send

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            wordLen = s[i:].split("#")[0]
            start = i + len(wordLen) + 1

            wordLen = int(wordLen)

            end = start + wordLen

            res.append(s[start:end])
            i = end
        
        return res
