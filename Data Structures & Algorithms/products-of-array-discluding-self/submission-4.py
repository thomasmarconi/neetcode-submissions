class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = [1] * n
        for i in range(n - 1):
            prefix[i+1] = prefix[i] * nums[i]

        postfix = [1] * n
        for i in range(n - 1, 0, -1):
            postfix[i-1] = postfix[i] * nums[i]

        res = []
        for i in range(n):
            res.append(prefix[i] * postfix[i])
        return res