class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = nums[0]
        for i in nums[1:]:
            res = max(i, res + i)
        return res