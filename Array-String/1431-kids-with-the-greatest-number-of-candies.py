class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        greatestnum = max(candies)
        result = []
        for i in candies:
            if i+extraCandies >= greatestnum:
                result.append(True)
            else:
                result.append(False)
        return result
            
