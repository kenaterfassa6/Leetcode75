# 215. Kth Largest Element in an Array — Medium — Heap / Priority Queue

```python
import heapq

class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        heap = [-num for num in nums]
        heapq.heapify(heap)
        res = 0
        for i in range(k):
            res = heapq.heappop(heap)
        return -res
```

<img width="1875" height="924" alt="image" src="https://github.com/user-attachments/assets/89ddff71-b529-45e0-baad-645ab4a4b727" />


## 1. Problem in my own words:

Given an array (nums) of numbers and an integer (k), return the kth largest number in nums without re-arranging the elements in nums.

## 2. Key idea/pattern:

I used a ‘Max-heap’ to obtain the largest number in the array each time an element was removed from the heap. However, Python provides a ‘Min-heap’ as default using the heapify function. Therefore, I negated all of the numbers in nums and then formed a heap from these numbers. Finally, I removed k elements from the heap and returned the negation of the last element removed from the heap.

## 3. Step-by-step approach:

a. Import heapq.

b. Form a list (heap) containing the negation of each number in nums.

c. Use heapq.heapify() to form a ‘Min-heap’ from the list which will act as a ‘Max-heap’ for the original numbers.

d. Initialise a variable (res) to 0.

e. Loop k times and assign to res the value returned from heapq.heappop(heap) for each iteration of the loop.

f. Return -res.

## 4. Walkthrough:

For nums = [3, 2, 1, 5, 6, 4] and k = 2, all of the numbers in nums are negated and stored in a list (heap) which then takes the form of [-3, -2, -1, -5, -6, -4]. Using the heapify function, this list is transformed into a ‘Min-heap’. As -6 is the smallest number (after negating the original numbers), it will be at the root of the heap. Initially res is 0. -6 is removed from the heap and assigned to res. Subsequently, the heap re-organises and -5 is now at the root. -5 is then removed from the heap and assigned to res. Finally, -res (i.e., 5) is returned – this represents the second largest number in nums.

## 5. Complexity:

The Time Complexity of this solution is O(n + k logn). Forming the list (heap) and forming a heap from this list both take O(n) time. Then, for k iterations, we perform ‘heappop’ operations on the heap – each of these operations takes O(logn) time (in the worst case). The Space Complexity of this solution is O(n) as an extra list (heap) was formed to store the negated values of the numbers in nums.

## 6. Edge cases:

Some edge cases that I considered include: a single element in the array, duplicate elements in the array and negative numbers in the array. For a single element array, I allowed my loop to execute once (as k will equal 1) and returned that single element. Duplicate elements can be managed as heaps permit duplicate elements and each of these duplicates will be removed from the heap. Negative numbers are managed by negating these numbers when forming the heap. Finally, the last removed element from the heap is negated again to produce the original value of that number.

## 7. Attempts and mistakes:

At first I struggled to implement heaps within my program despite knowing what Min- and Max-heaps are. I realised that I could negate all of the numbers in nums and then form a ‘Min-heap’ which would act as a ‘Max-heap’. Initially, I returned the value of res (without re-negating it). However, I later realised that the numbers had been negated when forming the heap and so corrected my program to return -res.
