from collections import Counter,defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        stash = defaultdict(list)
        for word in strs:
            stash[tuple(sorted(Counter(word).items()))].append(word)
        return list(stash.values())