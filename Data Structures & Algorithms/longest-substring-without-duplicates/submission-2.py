class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        i, res = 0, 0
        d = defaultdict(int)
        for j in range(len(s)):
            if s[j] in d:
                i = max(i, d[s[j]] + 1)
            d[s[j]] = j
            res = max(res, j - i + 1)
        return res