class Solution:
    def isPalindrome(self, s: str) -> bool:
        sn = ""
        for c in s:
            if 'a' <= c <= 'z' or '0' <= c <= '9':
                sn += c
            elif 'A' <= c <= 'Z':
                sn += c.lower()

        snlen = len(sn)
        for i in range(int(snlen / 2)):
            if sn[i] != sn[snlen - 1 - i]:
                return False
        return True