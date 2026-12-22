from collections import defaultdict, Counter
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for word in strs:
            print(tuple(sorted(word)))
            res[tuple(sorted(word))].append(word)
        return res.values()
