class Solution:
    def findMin(self, nums: List[int]) -> int:
        nlen = len(nums)
        left, right = 0, nlen - 1
        while left < right:
            mid = int((left + right) / 2)
            if nums[mid] < nums[right]:
                right = mid
            else:
                left = mid + 1
        return nums[left]