class Solution:
    def longestPalindrome(self, s: str) -> str:
        slen = len(s)
        if slen == 1:
            return s[0]
        res = s[0]
        for i in range(0, slen - 1):
            # use s[i] as centre
            k = 0
            while i - k >= 0 and i + k <= slen - 1 and s[i-k] == s[i+k]:
                res = max(res, s[i-k:i+k+1], key = len)
                k += 1
            # use s[i] and s[i + 1] as centre
            if s[i] == s[i + 1]:
                k = 0
                while i - k >= 0 and i + 1 + k <= slen - 1 and s[i-k] == s[i+1+k]:
                    res = max(res, s[i-k:i+k+2], key = len)
                    k += 1
        return res