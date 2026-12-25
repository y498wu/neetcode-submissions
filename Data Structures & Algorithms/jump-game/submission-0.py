class Solution:
    def canJump(self, nums: List[int]) -> bool:
        if len(nums) <= 1:
            return True
        return any(self.canJump(nums[i:]) for i in range(1, nums[0] + 1))