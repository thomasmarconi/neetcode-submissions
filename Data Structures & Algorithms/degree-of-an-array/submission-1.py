class Solution:
    def findShortestSubArray(self, nums: List[int]) -> int:
        seen = self.getCounts(nums)
        degree = max(v[0] for v in seen.values())
        subset = {k: v for k, v in seen.items() if v[0] == degree}
        smallest = float("inf") 
        for num in subset:
            diff = seen[num][2] - seen[num][1]
            if diff < smallest:
                smallest = diff
        return smallest + 1
            

    def getCounts(self, nums):
        seen = {}
        for i in range(len(nums)):
            num = nums[i]
            if num not in seen:
                seen[num] = [0, i, i] # [count, first, last]
            else:
                seen[num] = [seen[num][0] + 1, seen[num][1], i]
        return seen