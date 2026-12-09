
class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxValue = 0;
        i = 0;
        j = len(heights) - 1;

        while (i < j):
            maximum = (j - i) * min(heights[i], heights[j]);
            if (heights[i] <= heights[j]):
                i += 1;
            else:
                j -= 1;
            
            maxValue = max(maxValue, maximum);
        return maxValue;