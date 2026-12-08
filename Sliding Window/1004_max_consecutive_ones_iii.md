# 1004. Max Consecutive Ones III — Medium — Sliding Window

```python
class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left = 0 
        maxcount = 0
        zeros = 0
        for right in range(len(nums)):
            if nums[right]==0:
                zeros += 1
            while zeros>k:
                if nums[left]==0:
                    zeros -= 1
                left += 1
            maxcount = max(maxcount, right-left + 1)
        return maxcount
```

<img width="1889" height="914" alt="image" src="https://github.com/user-attachments/assets/db43ba91-2da9-4122-b60b-1dd050f09990" />


**1. Problem in my own words:** Given a list of numbers, return the maximum count of numbers in a substring that has k number of zeros in it.

**2. Key idea / pattern:** Using a sliding window method, I initialised ‘left’ to 0. Then I looped around the array and changed the position of ‘right’. For each item in nums I determined how many zeros were present within my window. If the value is larger than k, I moved ‘left’ to the right in order to reduce the number of zeros in the window to within the limit. Once a suitable window had been found I calculated its size and compared it to the current maximum.

**3. Step-by-step approach:**

a. Initialise left to 0 in order to indicate the beginning of the window.

b. Initialise maxcount to 0.

c. Initialise ‘zeros’ to 0 so that I can assess how many zeros are in a window.

d. Loop around the array. Let ‘right’ indicate the end of the window.

e. Should the current item be 0, add 1 to the value of zeros.

f. If there are now more zeros in the window than allowed (i.e. >k), enter a while loop and move ‘left’ to the right in order to reduce the size of the window.

g. Before moving ‘left’, should the item at this index also be 0, subtract 1 from zeros.

h. Find the size of the window by evaluating right – left + 1.

i. Compare this with ‘maxcount’ and update accordingly.

j. Finally return the value of maxcount.

**4. Walkthrough:** For nums = [1,1,1,0,0,0,1,1,1,1,0], and k=2. Initially, left is 0, zeros is 0 and maxcount is 0. As ‘right’ moves along the array, the first 3 items are 1s. Next there are 2 zeros. As this is still within the allowed number of zeros, the window is acceptable. Its size is 5. Therefore, maxcount is set to 5. Then, when a third zero is reached, zeros has the value 3 which is too high. ‘Left’ is then incremented in order to exclude the first zero from the window. Again, there are 2 zeros in the window. After further traversal,the window is now [0,0,1,1,1,1]. Its size is 6 and so maxcount is updated to 6. Eventually, another zero is analysed. Once more there are 3 zeros in the window. Again, ‘left’ is incremented until one zero has been excluded. The window is now once more acceptable. Despite these changes, the maximum window size continues to be 6. Hence, 6 is returned by the function.

**5. Complexity:** The time complexity is O(n). Both ‘left’ and right’ can each traverse the array at most once. Although there is a while loop within the for loop, the overall number of times ‘left’ is incremented will not exceed the array length. As for space complexity, only a constant number of variables are used and so this is O(1).

**6. Edge cases:** The edge cases are when all items in the array are 1s, when all items in the array are 0s, when k = 0; therefore no zeros can be flipped, when k is greater than, or equal to, the number of zeros in the array, when the largest acceptable window is either at the start or end of the array and when the largest acceptable window is neither at the start nor end of the array.

**7. Attempts and mistakes:** I initially used a brute force method with two nested loops but that gave me a bigger time complexity of O(n2). I then moved to using the sliding window approach since it was the best time and space efficient way of solving the problem.
