class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        totalsum = [0]*(len(gain)+1)
        for i in range(1,len(totalsum)):
            totalsum[i] = gain[i-1]+totalsum[i-1]
        return max(totalsum)
