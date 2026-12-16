class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for st in strs:
            Len = len(st)
            st =  str(Len) + "#" + st
            res += st

#        print("after loop, strs is", strs) 
#        res = "".join(strs)
        print(res)
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            word_len = s[i:].split("#", 1)[0]
            start = i + len(word_len) + 1
            end = start + int(word_len)

            res.append(s[start:end])
            i = end
            #print(res)
        
        return res
