# 238. Product of Array Except Self — Medium — Array / String

```python
class Solution:

    def productExceptSelf(self, nums: list[int]) -> list[int]:

        result = []

        def prod(lst):

            prod = 1

            for i in lst:
                prod *= i

            return prod

        total = prod(nums)

        for i in range(len(nums)):

            if nums[i] == 0:
                result.append(prod(nums[0:i]+nums[i+1:]))

            else:
                result.append(total//nums[i])

        return result
```
<img width="1898" height="918" alt="image" src="https://github.com/user-attachments/assets/10d60bf0-d0ef-46fb-b742-5369f10bf105" />

## 1. Problem in my own words:
Given a list of numbers, return an array with a list of the products of those numbers excluding the number on the current index.

## 2. Key idea / pattern:
Create a product function that takes a list as an argument and returns the product of the numbers in the list. Set up a variable that stores the product of the nums list by passing nums in the product function(total in our case). Iterate through the nums list and append the quotient of the total and the current number if the current number is not 0. But if its zero, calculate the product before the 0 and after the 0 separately and append that into the result. Return the result.

## 3. Step-by-step approach:

**a.** Create a product function that takes a list as an argument and returns the product of the numbers.

**b.** Create a variable total that stores the product of the nums by passing nums in the product function.

**c.** Iterate through the nums list.

**d.** Append the quotient of the total and the current number if the current number is not 0.

**e.** If the current number is 0, calculate the product before the 0 and after the 0 separately and append that into the result.

**f.** Return the result.

## 4. Walkthrough:
We are given a list of numbers: [1, 2, 3, 4]. Total becomes 24 since it stores the product of the numbers in the list. We then move to the loop the first index corresponds with the number 1. So we append 24/1 which is 24 to the result list. The second index corresponds with the number 2. As a result, we append 24/2 which is 12 to the result list. The third index corresponds with the number 3. As a result, we append 24/3 which is 8 to the result list. The final index corresponds with the number 4. As a result, we append 24/4 which is 6 to the result list. We finally return the result list which is [24,12,8,6].

## 5. Complexity:
Worst case time complexity is O(n²) as for a 0 number, we must generate a new list and also find the product. The space complexity is O(n) as we need to save both the products and sub lists.

## 6. Edge cases:
The edge cases are when we have one zero, multiple zeros, no zeros, negative numbers and a single element.

## 7. Attempts and mistakes:
The first time instead of storing the product of numbers in a separate variable(total in our case), I just embedded it in the else case where quotient is calculated. This resulted in a “Time Limit Exceeded” problem since we’re calling the function every time the loop runs. So I fixed the problem by storing the product in the variable total.
