class Solution:
    def pop_list_item(self, nums: List[int], remove: int) -> List[int]:
        n = nums.copy()
        n.remove(remove)
        return n

    def singleNumber(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            num = nums[i]
            if num not in self.pop_list_item(nums, nums[i]):
                return num
                