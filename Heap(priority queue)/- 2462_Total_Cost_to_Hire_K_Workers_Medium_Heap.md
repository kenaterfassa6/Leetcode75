# 2462. Total Cost to Hire K Workers — Medium — Heap / Priority Queue

```python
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
```

<img width="1889" height="924" alt="image" src="https://github.com/user-attachments/assets/83620e3a-44f0-4b91-bcad-f61c2d81b8b9" />


## 1. Problem in my own words:

Select k workers from an array of costs. At each stage, choose the worker (from either the beginning or end of the array) with the minimum cost. If two workers have the same cost then the worker with the lower index should be selected. Calculate the sum of costs for the selected workers.

## 2. Key idea/pattern:

Two Min-Heaps (referred to as ‘first’ and ‘last’) and two pointers were used. The ‘first’ and ‘last’ heaps contain costs for workers from the beginning and end of the array respectively. By analysing the top of each heap, a decision can be made on which worker to select. Once a worker has been selected, the next worker (from the relevant end of the array) is placed in the appropriate heap.

## 3. Step-by-step approach:

1. Import ‘heapq’ and create two empty heaps – ‘first’ and ‘last’.
2. Set l and r to 0 and len(costs)-1 respectively and set totalsum to 0.
3. Place ‘candidates’ number of elements (from both ends of the array) into ‘first’ and ‘last’ (provided that l ≤ r).
4. Repeat k times.
5. Compare the top of each heap and remove the smaller element (prioritising ‘first’ if both elements are equal). Add this element to totalsum.
6. If l ≤ r then place the next element (from the appropriate end of the array) into the relevant heap and update the associated pointer by incrementing l or decrementing r.
7. Return totalsum.

## 4. Walkthrough:

For costs = [5, 2, 4, 1, 3], k=3 and candidates=2, ‘first’ initially contains [2,5] and ‘last’ contains [1,3]. 1 is removed from ‘last’ and added to totalsum. Then 4 is placed in ‘last’. In the second iteration, 2 is removed from ‘first’ and added to totalsum (total now equals 3). As there are no further workers outside of the two heaps, nothing is placed in the heaps. Finally, 3 is removed from ‘last’ and added to totalsum (total now equals 6). 6 is then returned.

## 5. Complexity:

Time complexity is O((c+k)log(c+1)) where c is the number of candidates. Initialising the two heaps takes O(c log(c+1)) time and selecting k workers takes O(k log(c+1)) time. Space complexity is O(c) as at most c elements will be stored in each heap.

## 6. Edge cases:

Cases where the ‘first’ and ‘last’ candidates overlap, workers have equal costs and one of the heaps is empty need to be managed. Prior to placing an element in a heap, l ≤ r is checked to manage overlapping candidates. When the top of both heaps contain equal costs, ‘first’ is prioritised (workers with lower indices are favoured). Before accessing the top of a heap, we check whether elements are present in that heap to manage empty heaps.

## 7. Attempts and mistakes:

It was challenging to ensure that only suitable workers were selected. A single heap containing all workers could not be used to achieve this. Instead, two Min-Heaps and two pointers were used. Furthermore, the condition ‘l ≤ r’ was used to ensure that a worker was not placed in both heaps.
