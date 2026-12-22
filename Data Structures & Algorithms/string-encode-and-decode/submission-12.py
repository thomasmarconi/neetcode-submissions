class Solution:
    def encode(self, strs: List[str]) -> str:
        ret = ""
        for s in strs:
            ret = ret + str(len(s)) + "#" + s
        return ret

    def decode(self, s: str) -> List[str]:
        l = []
        i = 0
        while i < len(s):
            if s[i].isdigit():
                num = s[i]
                for j in range(len(s) - i):
                    if not s[i + j + 1].isdigit():
                        break
                    num = num + s[i + j + 1]
                if s[i + len(num)] == '#': # we have the beginning of a word
                    l.append(s[i+len(num)+1:i+len(num)+1+int(num)])
                    i = i+len(num)+1+int(num)
        return l