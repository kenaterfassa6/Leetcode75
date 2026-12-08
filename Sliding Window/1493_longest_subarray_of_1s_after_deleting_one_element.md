# 1493. Longest Subarray of 1's After Deleting One Element — Medium — Sliding Window

```python
class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        left = 0
        zeros = 0
        count = 0
        maxcount = 0
        if 0 not in nums:
            return len(nums)-1
        for i in range(len(nums)):
            if nums[i]==0:
                zeros += 1
            elif nums[i]==1:
                count += 1
            while zeros>1:
                if nums[left]==0:
                    zeros -= 1
                else:
                    count -= 1
                left += 1
            maxcount=max(maxcount,count)
        return maxcount
```

<img width="1904" height="913" alt="image" src="https://github.com/user-attachments/assets/2c38b4af-b657-4caa-bf8e-0fc1fd61870f" />


**1. Problem in my own words**: Given an array of binary numbers return the maximum number of consecutive 1’s we would have after deleting one element.

**2. Key idea / pattern**: I used the sliding window approach where I moved the left window as the number of 0’s in a subarray exceeds 1 because we want to remove 1 element.

**3. Step-by-step approach:**

a. Initialize left to 0 in order to indicate the beginning of the window.

b. Initialize count to 0.

c. Initialize maxcount to 0.

d. Initialize zeros to 0.

e. Create a for loop that iterates through nums with range.

f. Check if the current number(num[i]) is 0 or 1. If it’s 0 increment zeros by 1. If it’s 1 increment count by 1.

g. If there are now more zeros in the window than allowed (i.e. >1), enter a while loop and move ‘left’ to the right in order to reduce the size of the window.

h. Adjust count and zeros accordingly when iterating through the while loop.

i. Make maxcount the maximum between count and maxcount.

j. Return maxcount.

**4. Walkthrough**: Given nums = [1,1,0,1], the initial values are left = 0, zeros = 0, count = 0 and maxcount = 0. As there is at least one 0 within the array, we continue. For the first two items in the array, both are 1 so the count becomes 2. At the third item (which is 0), zeros is incremented to 1. However, count stays at 2. Finally, at the fourth item (which is 1), count is increased to 3. As there is just one 0 in the current window, the while loop is not run. We then check if count is larger than maxcount and update maxcount to 3. Finally, the function returns 3. Removing the 0 from the array gives us a subarray of 3 consecutive 1s.

**5. Complexity**: The time complexity is O(n) because we iterate through the array once using the for loop. Although there is a while loop within the for loop, the overall number of times ‘left’ is incremented will not exceed the array length. The space complexity is O(1) because we only use a constant number of variables.

**6. Edge cases:** The edge cases are when an array contains only 1s, when an array contains only 0, when an array contains exactly one 0, when an array contains a single element, when the longest subarray appears at the beginning or end of the array and the longest subarray appears in the middle of the array.

**7. Attempts and mistakes:** I initially considered using a sliding window to track the number of zeros and ones. I also needed to account for the fact that exactly one element must be deleted, even when the array contains only 1s. I handled this by checking whether the array contains any zeros and returning `len(nums)-1` if it does not.
