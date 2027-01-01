class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        while l <= r:
            median_idx = ((r - l) // 2) + l
            median = nums[median_idx]
            if median == target:
                return median_idx
            if median > target:
                r = median_idx - 1
            if median < target:
                l = median_idx + 1
        return -1