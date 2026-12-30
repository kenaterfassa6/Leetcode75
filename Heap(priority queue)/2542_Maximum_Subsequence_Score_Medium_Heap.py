import heapq

class Solution:
    def maxScore(self, nums1: list[int], nums2: list[int], k: int) -> int:
        lst = sorted(zip(nums2, nums1), reverse=True)
        heap = []
        maxscore = 0
        totalsum = 0

        for num2, num1 in lst:
            totalsum += num1
            heapq.heappush(heap, num1)

            if len(heap) == k:
                maxscore = max(maxscore, totalsum * num2)
                totalsum -= heapq.heappop(heap)

        return maxscore
