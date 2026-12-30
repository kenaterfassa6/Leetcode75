import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        heap = [-num for num in nums]
        heapq.heapify(heap)
        res = 0
        for i in range(k):
            res = heapq.heappop(heap)
        return -res
