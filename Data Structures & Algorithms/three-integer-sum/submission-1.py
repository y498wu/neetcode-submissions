class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        # [-3, -3, 0, 1, 2, 2]
        for i, a in enumerate(nums):
            l, r = i + 1, len(nums) - 1
            # we wanna skip the repetition if this num and prev num is the same; and also this num is NOT the first one in the array
            if a == nums[i - 1] and i > 0:
                continue
            while l < r:
                threeSum = nums[l] + nums[r] + a
                if threeSum == 0:
                    res.append([nums[r], nums[l], a])
                    l += 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                elif threeSum < 0:
                    l += 1
                else:
                    r -= 1
            
        return res