class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        left = 0
        zeros = 0
        count = 0
        maxcount = 0
        if 0 not in nums:
            return len(nums)-1
        for i in range(len(nums)):
            if nums[i]==0:
                zeros += 1
            elif nums[i]==1:
                count += 1
            while zeros>1:
                if nums[left]==0:
                    zeros -= 1
                else:
                    count -= 1
                left += 1
            maxcount=max(maxcount,count)
        return maxcount
            
            
