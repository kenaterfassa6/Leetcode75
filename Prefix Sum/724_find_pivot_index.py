class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        totalsum = [0]*(len(nums)+1)
        for i in range(1,len(totalsum)):
            totalsum[i]= totalsum[i-1]+nums[i-1]
        for j in range(1,len(totalsum)):
            if totalsum[j-1]==totalsum[len(totalsum)-1]-totalsum[j]:
                return j-1
        return -1
