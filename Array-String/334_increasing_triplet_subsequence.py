class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        smallest = float(inf)
        secondsmallest = float(inf)
        for i in nums:
            if i<=smallest:
                smallest = i
            elif i<=secondsmallest:
                secondsmallest = i
            else:
                return True
        return False
