class Solution:
    def minWindow(self, s: str, t: str) -> str:
        slen, tlen = len(s), len(t)
        if slen < tlen:
            return ""
        need = Counter(t)
        missing = tlen                      # chars of t not yet covered
        l = 0
        res = (0, slen + 1)
        for r in range(slen):
            if need[s[r]] > 0:              # this char was still needed
                missing -= 1
            need[s[r]] -= 1                 # expand
            while missing == 0:             # shrink while VALID
                if r - l + 1 < res[1]:
                    res = (l, r - l + 1)
                need[s[l]] += 1
                if need[s[l]] > 0:          # just dropped a needed char
                    missing += 1
                l += 1
        return "" if res[1] > slen else s[res[0]:res[0] + res[1]]