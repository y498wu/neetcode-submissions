class Solution:
    def numDecodings(self, s: str) -> int:
        if s == "":
            return 1
        if s[0] == '0':
            return 0
        
        res = self.numDecodings(s[1:])
        if len(s) >= 2 and int(s[:2]) <= 26:
            res += self.numDecodings(s[2:])
        return res