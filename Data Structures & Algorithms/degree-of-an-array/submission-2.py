class Solution:
    def findShortestSubArray(self, nums: List[int]) -> int:
        seen = self.getCounts(nums)
        degree = max(v[0] for v in seen.values())
        return min(last - first + 1 for c, first, last in seen.values() if c == degree)
            

    def getCounts(self, nums):
        seen = {}
        for i in range(len(nums)):
            num = nums[i]
            if num not in seen:
                seen[num] = [1, i, i] # [count, first, last]
            else:
                seen[num] = [seen[num][0] + 1, seen[num][1], i]
        return seen