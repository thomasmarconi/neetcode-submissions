class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        res = []

        for num in num_set:
            if num - 1 not in num_set:
                temp_res = [num]
                i = 1
                while num + i in num_set:
                    temp_res.append(num+i)
                    i += 1
                if len(temp_res) > len(res):
                    res = temp_res
        return len(res)