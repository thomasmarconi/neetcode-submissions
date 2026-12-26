class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1] * len(nums)
        for i in range(len(nums) - 1):
            prefix[i+1] = prefix[i] * nums[i]

        postfix = [1] * len(nums)
        for i in range(len(nums) - 1, 0, -1):
            postfix[i-1] = postfix[i] * nums[i]

        res = []
        for i in range(len(nums)):
            res.append(prefix[i] * postfix[i])
        return res