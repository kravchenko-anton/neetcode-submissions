import math

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)
        left_multilpier = 1;
        right_multilpier = 1;
        lenth = len(nums) - 1;
        for i in range(len(nums)):
            j = lenth - i;
            res[i] *= left_multilpier;
            res[j] *= right_multilpier;
            left_multilpier = (nums[i] * left_multilpier); 
            right_multilpier = (nums[j] * right_multilpier)

        return res