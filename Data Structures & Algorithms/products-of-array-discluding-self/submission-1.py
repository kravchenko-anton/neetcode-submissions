import math

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = []
        right = [0] * len(nums)
        left_multilpier = 1;
        right_multilpier = 1;
        for i in range(len(nums)):
            j = (len(nums) - 1) - i;
            left.append(left_multilpier)
            right[j] = right_multilpier;
            left_multilpier = (nums[i] * left_multilpier); 
            right_multilpier = (nums[j] * right_multilpier)

        result = [x * y for x, y in zip(left, right)]

        return result