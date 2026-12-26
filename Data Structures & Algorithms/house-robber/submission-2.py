class Solution:
    def rob(self, nums: List[int]) -> int:
        lenn = len(nums)
        if lenn == 1:
            return nums[0]
        dp = [0] * lenn
        dp[0], dp[1] = nums[0], max(nums[0], nums[1])
        for i in range(2, lenn):
            dp[i] = max(dp[i-1], dp[i-2] + nums[i])
        return max(dp[lenn-1], dp[lenn-2])