class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix, postfix = [1] * len(nums), [1] * len(nums)
        pre, post = 1, 1
        for i in range(len(nums)):
            pre *= nums[i]
            prefix[i] = pre
        for i in range(len(nums)-1, -1, -1):
            post *= nums[i]
            postfix[i] = post
        prefix = [1] + prefix + [1]
        postfix = [1] + postfix + [1]
        res = [1] * (len(nums) + 2)
        for i in range(1, len(nums)+1):
            res[i] = prefix[i-1] * postfix[i+1]
        return res[1:len(nums)+1]