class Solution:
    def findMin(self, nums: List[int]) -> int:
        nlen = len(nums)
        left, right = 0, nlen - 1
        while left < right:
            if nums[left] < nums[right]:
                return nums[left]
            mid = int((left + right) / 2)
            if nums[left] <= nums[mid]:
                left = mid + 1
            else:
                right = mid
        return nums[left]