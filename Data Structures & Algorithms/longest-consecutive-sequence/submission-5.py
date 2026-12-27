class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        longest = 0
        for num in nums_set:
            if num - 1 in nums_set:
                continue
            i = 1
            while num + i in nums_set:
                i += 1
            longest = max(longest, i)
        return longest
