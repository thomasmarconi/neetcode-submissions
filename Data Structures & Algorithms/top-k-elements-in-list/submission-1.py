from collections import defaultdict, Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # return [num for (num, n) in Counter(nums).most_common(k)]
        d = defaultdict(int)
        for num in nums:
            d[num] = d[num] + 1
        d2 = [k for k,v in sorted(d.items(), key=lambda item: item[1])][::-1]
        return d2[:k]
