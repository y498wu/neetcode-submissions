class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = nums[0]
        for i in range(len(nums)):
            for j in range(i + 1, len(nums) + 1):
                sub = nums[i:j]
                res = max(res, sum(sub))
        return res