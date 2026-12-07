from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        asc = {k: v for k, v in sorted(Counter(nums).items(), key=lambda item: item[1], reverse=True)}
        return list(asc)[:k]