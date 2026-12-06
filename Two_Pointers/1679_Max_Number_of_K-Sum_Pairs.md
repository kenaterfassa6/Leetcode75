
# 1679. Max Number of K-Sum Pairs — Medium — Two Pointers

```python
class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        nums.sort()

        left = 0
        right = len(nums)-1
        counter = 0

        while left < right:
            if nums[left]+nums[right] > k:
                right -= 1
            elif nums[left]+nums[right] < k:
                left += 1
            else:
                left += 1
                right -= 1
                counter += 1

        return counter
```
<img width="1889" height="923" alt="image" src="https://github.com/user-attachments/assets/b8dec9a7-3ce5-4b85-b1e4-1bf2b951cae4" />

## 1. Problem in my own words:

Given an array of nums return the number of pairs that sum up to k.

## 2. Key idea / pattern:

I used sorting and the two pointer method to solve this problem. I sorted the array to be as close as possible in finding the sum.

## 3. Step-by-step approach:

a. Sort the nums array.

b. Set the left and the right pointers to 0 and len(nums)-1 respectively.

c. Set counter to 0.

d. Create a while loop that goes through the loop in 3 conditions.

e. If the sum of the left side and the right side is greater than the target, decrement right by 1.

f. If the sum of the left side and the right side is less than the target, increment left by 1.

g. If the sum of the left side and the right side is equal to the target, decrement right by 1 and increment left as well as counter by 1.

h. Return counter.

## 4. Walkthrough:

Given the array nums [1,2,3,4,5] with k = 5. We set our left and right to 0 and 4 respectively. On the first iteration, 1+5 > 5 so right becomes 3. On the second iteration, 1+4=5 so left = 1 and right = 2. The counter also increments by 1. On our third iteration, 2+3 is 5 so the left becomes to and the right becomes 1. Our counter increments by one and becomes 2. Since left>right our loop stops and returns 2.

## 5. Complexity:

The time complexity is O(nlogn) since sorting is involved even though the two pointers gives us a complexity of O(n). The space complexity is O(n) as a result of the sorting because the extra space needed by python to sort the array gets bigger with the size of the array.

## 6. Edge cases:

The edge cases are when there are no valid pairs, when the array contains only two elements, when there are duplicate numbers and when all elements can be paired.

## 7. Attempts and mistakes:

Since I decided to use two pointers technique, I had to identify the valid conditions to move my pointers especially when I find a valid pair. I made the left and right pointers move 1 step in that case, since we used both to find a valid pair.
