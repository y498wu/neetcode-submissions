class Solution:
    def rob1(self, nums: List[int]) -> int:
        lon = len(nums)
        if lon == 1:
            return nums[0]

        dp = [0] * lon
        dp[0], dp[1] = nums[0], max(nums[0], nums[1])
        for i in range(2, lon):
            dp[i] = max(dp[i-1], nums[i] + dp[i-2])
        return max(dp[lon-1], dp[lon-2])

    def rob(self, nums: List[int]) -> int:
        # if len(nums) == 1:
        #     return nums[0]
        return max(self.rob1(nums[1:]), self.rob1(nums[:len(nums)-1]))