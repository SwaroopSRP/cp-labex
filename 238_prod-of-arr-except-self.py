class Solution:
    def productExceptSelf(self, nums):
        res = [1] * len(nums)

        # left pass
        left = 1
        for i in range(len(nums)):
            res[i] = left
            left *= nums[i]

        # right pass
        right = 1
        for i in range(len(nums)-1, -1, -1):
            res[i] *= right
            right *= nums[i]

        return res
