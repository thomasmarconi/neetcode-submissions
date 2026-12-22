class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        res = 0
        i = 0
        while i < len(nums):
            if nums[i] == val:
                nums.pop(i)
            else:
                res += 1
                i += 1
        return res