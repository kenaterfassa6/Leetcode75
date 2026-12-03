class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        result = []
        def prod(lst):
            prod  = 1
            for i in lst:
                prod*=i
            return prod
        total = prod(nums)
        for i in range(len(nums)):
            if nums[i] == 0:
                result.append(prod(nums[0:i]+nums[i+1:]))
            else:
                result.append(total//nums[i])
        return result
            


