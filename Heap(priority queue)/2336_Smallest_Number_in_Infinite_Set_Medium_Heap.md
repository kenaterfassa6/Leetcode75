# 2336. Smallest Number in Infinite Set — Medium — Heap / Priority Queue

```python
import heapq

class SmallestInfiniteSet:

    def __init__(self):
        self.heap = []
        self.checked = set()
        self.curr = 1

    def popSmallest(self) -> int:
        if self.heap:
            num = heapq.heappop(self.heap)
            self.checked.remove(num)
            return num
        num = self.curr
        self.curr += 1
        return num

    def addBack(self, num: int) -> None:
        if num < self.curr and num not in self.checked:
            heapq.heappush(self.heap, num)
            self.checked.add(num)
```

<img width="1891" height="904" alt="image" src="https://github.com/user-attachments/assets/01953474-49fb-4c9b-8d2b-4c6bd022bcbc" />


## 1. Problem in my own words:

Implement popSmallest() to remove and return the smallest number from a set (which contains all positive integers) and addBack() to re-add a number to the set provided that the number is not currently in the set.

## 2. Key idea/pattern:

A Min-Heap, a set and a variable (curr) were used to solve this problem. As it is not possible to store all positive integers in a heap, curr was used to store the smallest number (from the infinite set of positive integers) that has never been removed. Numbers which have been re-added to the set were stored in a Min-Heap and a set (named ‘checked’) was used to ensure that a number is not added to the Min-Heap more than once. While the Min-Heap is not empty, the smallest number from the heap is popped and returned. However, if the Min-Heap is empty then curr is first increased by 1 and then returned whilst retaining its original value in num.

## 3. Step-by-step approach:

a. Import the ‘heapq’ module.

b. Create an empty list (heap) and an empty set (checked). Initialise a variable (curr) to 1 within the `__init__()` function.

c. Within popSmallest(), if the Min-Heap is not empty then pop (and store in num) the smallest number from the Min-Heap.

d. Remove num from ‘checked’ and return num.

e. However, if the Min-Heap is empty then curr is set to equal num, curr is then increased by 1 and num is returned.

f. Within addBack(), check that num is smaller than curr and that num is not present in ‘checked’.

g. If these criteria are met then num is added to the Min-Heap (using heapq.heappush()) and also added to ‘checked’.

## 4. Walkthrough:

Initially both ‘heap’ and ‘checked’ are empty and curr equals 1. On the first call to popSmallest(), as ‘heap’ is empty, num is set to equal curr (1) and curr is then increased to 2. Num is then returned. On the second call to popSmallest(), 2 is returned and curr is increased to 3. Now suppose that addBack(1) is called. As 1 is smaller than curr (3) and 1 is not in ‘checked’, 1 is added to both ‘heap’ and ‘checked’. On another call to popSmallest(), 1 is popped from ‘heap’ and removed from ‘checked’. 1 is then returned and curr remains at 3. On a further call to popSmallest(), ‘heap’ is empty and so 3 is returned and curr is increased to 4.

## 5. Complexity:

The Time Complexity of the `__init__()` function is O(1) as only an empty list, an empty set and a variable are initialised. PopSmallest() has a Time Complexity of O(log(m+1)) (where m is the number of elements in the Min-Heap) when the Min-Heap is not empty (as popping an item from a Min-Heap takes O(log(m+1)) time) and O(1) when the Min-Heap is empty (as only variable manipulation occurs). AddBack() has a Time Complexity of O(log(m+1)) when a number is added to the Min-Heap and O(1) on average when a number is not added to the Min-Heap. Overall, the Space Complexity of this solution is O(m) as both ‘heap’ and ‘checked’ contain numbers which have been re-added to the set and have not yet been removed from the set.

## 6. Edge cases:

I considered several special cases such as re-adding a number to the set which has not been removed from the infinite set, re-adding the same number more than once and calling popSmallest() when the Min-Heap is empty. Prior to re-adding a number to the set, I checked that the number was smaller than curr so that it could be added to the Min-Heap. To avoid adding duplicate numbers to the Min-Heap, I checked that the number was not already present in ‘checked’. When the Min-Heap is empty, I return the current value of curr (after setting num to equal this value and increasing curr by 1).

## 7. Attempts and mistakes:

As mentioned above, determining how to represent an infinite set (without actually storing all of the positive integers in a data structure) posed a problem. Instead of storing all of the positive integers in a Min-Heap, I used a variable (curr) to store the smallest number (from the infinite set of positive integers) which has never been removed. Only numbers which have been re-added to the set were stored in the Min-Heap. Furthermore, I ensured that numbers which are in the infinite set were not added to the Min-Heap. This was achieved by checking that num was both smaller than curr and not present in ‘checked’.
