class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        d = defaultdict(int)
        res = 0
        l = 0
        for r in range(len(s)):
            d[s[r]] += 1
            if r - l + 1 - max(d.values()) <= k:
                res = max(res, r - l + 1)
            else:
                while l < r:
                    d[s[l]] -= 1
                    l += 1
                    if r - l + 1 - max(d.values()) <= k:
                        res = max(res, r - l + 1)
                        break
        
        return res
