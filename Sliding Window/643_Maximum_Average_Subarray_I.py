class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        currentsum = 0
        for i in range(k):
            currentsum += nums[i]
        maxcurrentav = currentsum/k
        for j in range(1,len(nums)-k+1):
            currentsum = currentsum-nums[j-1]+nums[j+k-1]
            currentav = currentsum/k
            maxcurrentav = max(maxcurrentav,currentav)
        return maxcurrentav


