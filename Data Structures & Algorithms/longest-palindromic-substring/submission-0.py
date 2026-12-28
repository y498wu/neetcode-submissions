class Solution:
    def isPalindrome(self, s):
        slen = len(s)
        for i in range(slen // 2):
            if s[i] != s[slen - i - 1]:
                return False
        return True

    def longestPalindrome(self, s: str) -> str:
        slen = len(s)
        res = ""
        for i in range(slen):
            for j in range(i+1, slen+1):
                if self.isPalindrome(s[i:j]) and len(s[i:j]) > len(res):
                    res = s[i:j]
        return res