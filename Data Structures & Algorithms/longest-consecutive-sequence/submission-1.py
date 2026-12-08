class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0;
        checker = set(nums)
        for n in checker:
            if (n - 1 not in checker):  
                length = 0;
                while ((n + length) in checker):
                    length += 1;
                longest = max(longest, length);

        return longest
        