class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + '#' + s
        return res

    def decode(self, s: str) -> List[str]:
        i, slen, res = 0, "", []
        while i < len(s):
            if ord('0') <= ord(s[i]) <= ord('9'):
                slen += s[i]
                i += 1
            elif s[i] == '#':
                res.append(s[i+1:i+1+int(slen)])
                i += 1+int(slen)
                slen = ""
        return res