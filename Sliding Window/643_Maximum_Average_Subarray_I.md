
# 643. Maximum Average Subarray I — Easy — Sliding Window

## Solution

```python
class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        currentsum = 0

        for i in range(k):
            currentsum += nums[i]

        maxcurrentav = currentsum/k

        for j in range(1, len(nums)-k+1):
            currentsum = currentsum-nums[j-1]+nums[j+k-1]
            currentav = currentsum/k
            maxcurrentav = max(maxcurrentav, currentav)

        return maxcurrentav
```
<img width="1884" height="903" alt="image" src="https://github.com/user-attachments/assets/2daac678-5aa7-4ab9-a863-91a491098965" />

## 1. Problem in my own words:

Given an array of numbers, find the maximum average that spans k number of elements from the array.

## 2. Key idea / pattern:

I used sliding window technique. It involves subtracting the previous number adding the next number.

## 3. Step-by-step approach:

a. Initialize a variable called currentsum.

b. Use a for loop to determine the sum of the first k elements.

c. Divide this sum by k and save this value as maxcurrentav.

d. Use a further for loop to move the window along the array.

e. Remove an element from and add an element to the current sub-array.

f. Find the average of this new sub-array. If it is higher than the current maxcurrentav, change the value of maxcurrentav.

g. Finally, output maxcurrentav.

## 4. Walkthrough:

For the array nums = [2, 4, 6, 8, 10] and k = 2, first currentsum is initialised. Then, a for loop is used to sum the first two elements (2 and 4) and assign this to currentsum. This gives a currentsum of 6. Therefore, the initial average is 6/2 = 3 which is saved as maxcurrentav. In the first iteration of the second for loop, we remove the 0 th element (2) and add on the 2 nd (6). currentsum is now 10 and the sub-array is [4, 6]. The average is therefore 10/2 = 5 and maxcurrentav is changed to 5. Next, we remove 4 and add on 8. currentsum is now 14 and the average is 7. Again, maxcurrentav is updated to 7. Then, we remove 6 and add on 10. currentsum is 18 and so the average is 9. As this is larger than the previous maximum average, maxcurrentav is changed to 9. Finally, we output 9.

## 5. Complexity:

As both loops simply move along the array, the time complexity is O(n). Only a constant number of variables are used to hold information regarding the currentsum, averages and for loop counters. Thus, the space complexity is O(1).

## 6. Edge cases:

The edge cases are where k is the same as the array length, where k is 1, where there are negative numbers within the array and where all numbers are the same. Also, edge cases arise when the sub-array with the largest average is the first or last sub-array.

## 7. Attempts and mistakes:

Initially, I had defined the incorrect bounds for the second for loop and so did not account for the last sub-array. I had also referenced the incorrect element to remove from the current sub-array. Both of these were resolved by modifying the bounds of the for loop and by subtracting nums[j-1] and adding nums[j+k-1].
