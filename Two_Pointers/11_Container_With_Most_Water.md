
# 11. Container With Most Water — Medium — Two Pointers / Array

## Solution

```python
class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height)-1
        maxarea = 0

        while right > left:
            area = min(height[left], height[right]) * (right-left)
            maxarea = max(maxarea, area)

            if height[left] < height[right]:
                left += 1
            elif height[left] > height[right]:
                right -= 1
            else:
                left += 1

        return maxarea
```
<img width="1895" height="911" alt="image" src="https://github.com/user-attachments/assets/0f67aa68-e321-4e7e-a691-10c45508380f" />

## 1. Problem in my own words:

Given an array, find the maximum area of a container formed by two lines which represent the height and the x-axis which represent the width.

## 2. Key idea / pattern:

I used the two pointer approach to find the maximum possible area by sliding to the left when the left height is smaller and sliding to the right when the right height is smaller.

## 3. Step-by-step approach:

a. Set variables left and right to 0 and len(height)-1 respectively.

b. Set a max area variable to 0.

c. Use a while loop to go through the left and right in such a way that the right decrements by 1 if its smaller than the left and the left increments by 1 if its smaller than the right.

d. Calculate the area and set maximum area to the maximum of both.

e. Return max.

## 4. Walkthrough:

Using the array height = [1,8,6,2,5,4,8,3,7], with the left pointer at 0 and the right pointer at 8, we initially calculate the area to be (8-0)*min(1,7) = 8. Our maxarea becomes 8. As the height on the left (1) is less than that on the right (7), we increment left by 1. Each time this is done, we again calculate the area and compare it with our current maxarea, changing it when appropriate. Moving to pointers at positions 1 and 8, we have heights of 8 and 7 respectively. The area here is (8-1)*7 = 49. As this exceeds our current maxarea, we change it to 49. We continue to shift the pointer with the smaller height and analyse further possibilities in this way. Finally, when the two pointers intersect, the loop ends and we output 49 as our maximum area.

## 5. Complexity:

The time complexity is O(n) since we only used a while loop to go through the array. The space complexity is O(1) since we just used variables to store our data.

## 6. Edge cases:

The edge cases are when the array contains only two heights, when both lines have equal heights, when heights are all equal, when one or more heights are zero and when the tallest lines are close together rather than far apart.

## 7. Attempts and mistakes:

My initial attempt was using the tallest height as a standard from which the other areas can be calculated but that was a problem since that approach didn’t guarantee me the maximum area. So I used the two pointer approach to solve this problem.
