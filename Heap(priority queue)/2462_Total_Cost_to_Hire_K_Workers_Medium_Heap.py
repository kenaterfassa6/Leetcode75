import heapq

class Solution:
    def totalCost(self, costs: list[int], k: int, candidates: int) -> int:
        first = []
        last = []
        l = 0
        r = len(costs)-1
        totalsum = 0

        for i in range(candidates):
            if l <= r:
                heapq.heappush(first, costs[l])
                l += 1

        for i in range(candidates):
            if l <= r:
                heapq.heappush(last, costs[r])
                r -= 1

        for i in range(k):
            if not last or (first and first[0] <= last[0]):
                totalsum += heapq.heappop(first)
                if l <= r:
                    heapq.heappush(first, costs[l])
                    l += 1
            else:
                totalsum += heapq.heappop(last)
                if l <= r:
                    heapq.heappush(last, costs[r])
                    r -= 1

        return totalsum
