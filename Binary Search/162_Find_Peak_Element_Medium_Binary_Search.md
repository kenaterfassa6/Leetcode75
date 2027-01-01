**162. Find Peak Element — Medium — Binary Search**

```python
class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        l = 0
        r = len(nums) - 1

        while l < r:
            mid = (l + r) // 2

            if nums[mid] < nums[mid + 1]:
                l = mid + 1
            else:
                r = mid

        return l
```

<img width="1862" height="929" alt="image" src="https://github.com/user-attachments/assets/5a366c15-9a53-4012-a6e4-3897b712e98e" />


**1. Problem in my own words:**

Find and return the index of a ‘peak’ element in an array (nums). A peak element is one that is greater than both of its adjacent elements. Any of the peak elements in an array can be chosen and its index returned.

**2. Key idea/pattern:**

I performed a Binary Search on the array by comparing the value at ‘mid’ with that at ‘mid + 1’. If the value at ‘mid’ is less than the value at ‘mid + 1’, then there is guaranteed to be a peak element in the right-hand portion of the array. Otherwise, there is guaranteed to be a peak element at ‘mid’ (or in the left-hand portion of the array). Therefore, at each stage of the Binary Search, we can disregard approximately one-half of the search space.

**3. Step-by-step approach:**

1. Set ‘l’ to 0 and ‘r’ to the final index of the array.
2. While ‘l’ is less than ‘r’, determine ‘mid’.
3. If nums[mid] is less than nums[mid + 1], set ‘l’ to mid + 1.
4. Else, set ‘r’ to mid (as nums[mid] may be a peak element).
5. Continue doing so until ‘l’ and ‘r’ refer to the same element.
6. Finally, return ‘l’, which gives the index of a peak element.

**4. Walkthrough:**

Given nums = [1, 2, 1, 3, 5, 6, 4]

| **l** | **r** | **mid** | **Comparison** | **Update** |
|-------|-------|---------|----------------|------------|
| 0     | 6     | 3       | 3 < 5          | l = 4      |
| 4     | 6     | 5       | 6 > 4          | r = 5      |
| 4     | 5     | 4       | 5 < 6          | l = 5      |

As ‘l’ and ‘r’ are now equal, the while loop stops and ‘l’ is returned.

Result: 5

**5. Complexity:**

- Time Complexity: O(log n) — At each stage of the Binary Search, the size of the section of the array being examined is approximately halved.
- Space Complexity: O(1) — Only a fixed number of variables are utilised.

**6. Edge cases:**

- An array with a single element: Since ‘l’ and ‘r’ are both 0, the while loop is skipped and index 0 is returned.
- A strictly increasing array: Since nums[mid] is always smaller than nums[mid + 1], ‘l’ is repeatedly updated to mid + 1 until it reaches the last index, which is returned.
- A strictly decreasing array: Since nums[mid] is always greater than nums[mid + 1], ‘r’ is repeatedly updated to mid until it reaches the first index, which is returned.
- An array with several peak elements: At each stage of the Binary Search, the section of the array which is guaranteed to contain a peak element is retained. As we only need to find one peak element, returning the index of any such element is sufficient.

**7. Attempts and mistakes:**

Originally, I was unsure how to perform a Binary Search on an unsorted array. I thought that moving to the right-hand side of the array may cause us to lose a peak element which lies on the left-hand side.

However, I recognised that even if there is a peak element on the left-hand side of the array, we can disregard that section of the array provided that there is guaranteed to be a peak element on the right-hand side (since we only need to find one such element).
