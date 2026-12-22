class Solution:
    def findShortestSubArray(self, nums: List[int]) -> int:
        stats = self.getStats(nums)
        degree = max(count for count, _, _ in stats.values())
        return min(last - first + 1 for c, first, last in stats.values() if c == degree)
            

    def getStats(self, nums):
        stats = {}
        for i, num in enumerate(nums):
            if num not in stats:
                stats[num] = [0, i, i] # [count, first, last]
            stats[num][0] += 1
            stats[num][2] = i
        return stats