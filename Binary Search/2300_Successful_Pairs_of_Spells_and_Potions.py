class Solution:
    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:
        potions.sort()
        result = []
        for i in spells:
            left = 0
            right = len(potions)-1
            while left<=right:
                mid = (left+right)//2
                if i*potions[mid]>=success:
                    right = mid-1
                else:
                    left = mid+1
            result.append(len(potions)-left)
        return result
