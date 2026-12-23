class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        res = 0
        for n in nums:
            if n-1 in s:
                continue
            else:
                res = max(res, 1)
                tmp = 1
                while n+1 in s:
                    tmp += 1
                    n += 1
                res = max(tmp, res)
        return res