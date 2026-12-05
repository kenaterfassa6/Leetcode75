# 283. Move Zeroes — Easy — Two Pointers

```python
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        idx = 0

        for i in range(len(nums)):
            if nums[i] != 0:
                if i != idx:
                    nums[idx] = nums[i]
                    nums[i] = 0
                idx += 1
```
<img width="1884" height="919" alt="image" src="https://github.com/user-attachments/assets/ce35c6cc-e970-4b4e-91e7-c43b6e4d3c74" />

**1. Problem in my own words:**

Given a list of numbers, move all zeros to the end while maintaining the relative order of the nonzero numbers.

**2. Key idea / pattern:**

I used two pointers approach one pointer iterating through the nums and the other is idx that increments when we find a non zero number in the nums.

**3. Step-by-step approach:**

a. Set a variable idx to zero.

b. Use a for loop to iterate through nums.

c. If the idx and the current loop index aren’t the same replace the nums[idx] with num[i] (The current number according to the loop) and set the nums[i] to zero.

d. Increment the index by one.

**4. Walkthrough:**

Let nums be defined as [0, 1, 0, 3, 12]. Initially idx is set as 0. As we loop though our array we see that index 0 has a value of 0 and so ignore it. Index 1 contains the value 1 which we assign to nums[idx] and then increase idx. We do the same for 3 and 12. Our array then looks like [1, 3, 12, 0, 0].

**5. Complexity:**

The time complexity is O(n) since we iterate through nums using a for loop only once. The space complexity is O(1) because we didn’t use extra data structures like lists to append the new version of the list.

**6. Edge cases:**

An empty list, a list containing only one element, zeros at the beginning and zeros at the end.

**7. Attempts and mistakes:**

On my first attempt, I failed a test case with the input [1]. I then solved the problem by creating an if condition of if idx!= i so that it passes the test.
