class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        for i in range(len(nums)):
            left = i
            mid = left + 1
            right = len(nums) - 1
            if i > 0 and nums[left] == nums[left - 1]:
                continue
            while mid < right:
                l,m,r =  nums[left], nums[mid], nums[right] 
                s = l + m + r
                if s == 0 and [l,m,r] not in res:
                    res.append([l,m,r])
                    mid += 1
                    while mid < right and nums[mid - 1] == nums[mid]:
                        mid += 1 
                elif s < 0:
                    mid += 1
                    while mid < right and nums[mid - 1] == nums[mid]:
                        mid += 1 
                elif s > 0:
                    right -= 1
                    while mid < right and nums[right + 1] == nums[right]:
                        right -= 1
            
        return res

