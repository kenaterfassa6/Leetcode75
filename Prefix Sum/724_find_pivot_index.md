
# 724. Find Pivot Index — Easy — Prefix Sum

```python
class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        totalsum = [0] * (len(nums)+1)

        for i in range(1, len(totalsum)):
            totalsum[i] = totalsum[i-1] + nums[i-1]

        for j in range(1, len(totalsum)):
            if totalsum[j-1] == totalsum[len(totalsum)-1] - totalsum[j]:
                return j-1

        return -1
```

<img width="1896" height="913" alt="image" src="https://github.com/user-attachments/assets/58c88c99-9962-46c9-a8cc-d8552783e958" />


## 1. Problem in my own words

Given an array of numbers, find the index where the sum of all the numbers to its left is equal to the sum of all the numbers to its right.

## 2. Key idea / pattern

I made use of a prefix sum and added the running total of the array into a new array called totalsum. This enabled me to quickly find the total to the left and right of any index.

## 3. Step-by-step approach

a) Form an array, totalsum, with len(nums)+1 zero entries. The first entry is for when there are no elements in the array.

b) Iterate through the array and compute the running total. This is done by adding the current element to the last computed running total.

c) Iterate through the array totalsum (starting from index 1).

d) Compare the left and right totals. The left total is given by totalsum[j - 1]. The right total can be formed by taking the total (totalsum[len(totalsum)-1]) and subtracting totalsum[j].

e) If these totals be the same, then the corresponding index in the original array is j-1. Therefore, return j-1.

f) If no pivot index can be located after examining all of the potential pivot indexes, then return -1.

## 4. Walkthrough

For the array nums = [1, 7, 3, 6, 5, 6], I initially form the prefix sum array. This produces a totalsum array of [0, 1, 8, 11, 17, 22, 28]. Note that the last entry, 28, is the total of the original array.

Next I examine all of the potential pivot indexes. For index 0, the left total is 0 and the right total is 27. These are not the same. For index 1, the left total is 1 and the right total is 20. Again, these are not the same. For index 2, the left total is 8 and the right total is 17. These are still not the same.

Finally, for index 3, the left total is given by totalsum[3] = 11. The right total can be calculated by taking the total (28) and subtracting totalsum[4] (also 11). As the left and right totals are the same, I return index 3.

## 5. Complexity

The time complexity is O(n). This is because the initial loop for forming the prefix sum occurs in O(n) time. Then, the next loop for examining each potential pivot index also takes O(n) time. The space complexity is O(n) as I generate an array, totalsum, which holds n+1 running totals.

## 6. Edge cases

The edge cases are when nums is empty, when the pivot index is the first index, when the pivot index is the last index, when there is no pivot index, when negative numbers are included in nums and when there are multiple potential pivot indexes.

## 7. Attempts and mistakes

Since I understood the concept very well I got the answer on one go.
