class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sorted_array = sorted(nums);
        res = []
        for index_general, n in enumerate(sorted_array):
            if (index_general > 0  and sorted_array[index_general - 1] == n):
                continue
            i = index_general + 1;
            j = len(sorted_array) - 1;
            while (i < j):
                sum = sorted_array[i] + sorted_array[j];
                if (sum + n == 0):
                    res.append([sorted_array[i], sorted_array[j], n]);
                    i += 1;
                    while (sorted_array[i] == sorted_array[i - 1] and i < j):
                        i += 1;
                
                elif (sum + n > 0):
                    j -= 1;
                else:
                    i += 1;
                
                
                
        return res;