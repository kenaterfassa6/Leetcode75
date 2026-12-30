# 2542. Maximum Subsequence Score — Medium — Heap / Priority Queue

```python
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
```
<img width="1899" height="905" alt="image" src="https://github.com/user-attachments/assets/35774a64-ddb1-40d6-9fa7-68c87af8e0b3" />

## 1. Problem in my own words:

Select k indices from two arrays (nums1 and nums2) so that the sum of the numbers from nums1 (for these indices) multiplied by the minimum of the numbers from nums2 (for these indices) is as large as possible.

## 2. Key idea / pattern:

A greedy method and Min-Heap were used to solve this problem. Pairs of numbers from nums2 and nums1 were formed and sorted in descending order. The current number from nums2 was then used as the ‘minimum’ number when determining the score. A Min-Heap was used to store the numbers from nums1 (and remove the smallest of these numbers following each determination of the score).

## 3. Step-by-step approach:

1. Import heapq.
2. Form a list (lst) from nums2 and nums1 (using zip()) and sort this list in descending order.
3. Initialise an empty heap as well as two variables (maxscore and totalsum) to 0.
4. For each element in lst, add the number from nums1 to totalsum and place this number in a heap.
5. Once the heap contains k numbers, determine maxscore as the maximum of its current value and totalsum multiplied by num2.
6. At this point, remove the smallest number from the heap and subtract it from totalsum.
7. Return maxscore.

## 4. Walkthrough:

For nums1 = [1, 3, 3, 2], nums2 = [2, 1, 3, 4] and k = 3, lst is [(4, 2), (3, 3), (2, 1), (1, 3)]. 2, 3 and 1 are placed in a heap and totalsum is 6. As there are k elements in the heap, maxscore is 6×2 = 12. The smallest element (1) is then removed from the heap and totalsum becomes 5. For the final element (3) in lst, 3 is added to totalsum (making totalsum = 8) and the score is 8×1 = 8. However, this score is less than maxscore (12) so maxscore is not changed. 12 is then returned.

## 5. Complexity:

The time complexity of this solution is O(nlogn), O(n) is required to form pairs from nums1 and nums2, O(nlogn) is required to sort these pairs and O(nlog(k+1)) is required to perform operations on the heap (during the loop). The space complexity is O(n) as n pairs are stored in lst and at most k elements are stored in the heap.

## 6. Edge cases:

Special cases include k = 1, k being equal to the length of nums1 and having duplicate values in the arrays. For k = 1, the score for each pair is determined. If k is equal to the length of nums1 then the score is determined once all elements have been placed in the heap. Duplicate values can be stored in a heap and zip() ensures that the correct elements from both arrays are paired together.

## 7. Attempts and mistakes:

It proved difficult to determine both the sum of selected elements from nums1 and the minimum element from nums2 so as to maximise the resulting score. Simply selecting the k largest elements from nums1 does not ensure that the score will be as large as possible. To overcome this problem, pairs of elements from nums1 and nums2 were sorted (in descending order based on nums2’s elements) and a Min-Heap was used to store larger elements from nums1 for later use.
