class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:

        def check(mid):
            count = 0

            for i in piles:
                count += (i + mid - 1) // mid

            return count <= h

        l = 1
        r = max(piles)
        result = r

        while l <= r:
            mid = (l + r) // 2

            if check(mid):
                result = mid
                r = mid - 1
            else:
                l = mid + 1

        return result
