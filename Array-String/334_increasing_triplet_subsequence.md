# 334. Increasing Triplet Subsequence — Medium — Array / Greedy

```python
class Solution:

    def increasingTriplet(self, nums: list[int]) -> bool:

        smallest = float('inf')

        secondsmallest = float('inf')

        for i in nums:

            if i <= smallest:
                smallest = i

            elif i <= secondsmallest:
                secondsmallest = i

            else:
                return True

        return False
```

<img width="1884" height="918" alt="image" src="https://github.com/user-attachments/assets/4bb309e0-931c-4090-b4bf-19460688c744" />

## 1. Problem in my own words

Given an array of nums check whether there are triplets with their index being i,j and k respectively such that i<j<k and nums[i]<nums[j]<nums[k].

## 2. Key idea / pattern

The main idea is using Greedy algorithm because it gives us the greatest chance of finding triplets by finding the smallest and second smallest numbers in our nums array. We then check for the existence of a number greater than the second smallest so that we can return True since we found a triplet. Otherwise we return False.

## 3. Step-by-step approach

**a.** Create two variables smallest and second smallest and set them to infinity.

**b.** Loop through the nums and check for conditions below.

**c.** If the current num is less than or equal to the smallest num, set the smallest num to the current num.

**d.** Else if the current num is greater than the smallest num but less than or equal to the second num, set the second smallest num to the current num.

**e.** Otherwise return True since its greater than the second smallest num.

**f.** Finally, return False if our loop didn’t return True.

## 4. Walkthrough

We are given the list [2, 1, 5, 0, 4, 6]. Initially the smallest and the second smallest are set to infinity. Then as we iterate through the nums using the for loop, smallest becomes 2 for the first iteration. For the second iteration, since 1 is less than 2 we set the smallest to 1. For the third iteration, 5 is greater than smallest but less than the second smallest so we set the second smallest to 5. For the 4th iteration, since 0 is less than the smallest ,we set smallest to 0. For the 5th iteration, we set second smallest to 4 since it’s less than the second smallest. For the final iteration, 6 is greater than both the smallest and the second smallest,so we return True.

## 5. Complexity

The Time Complexity becomes O(n) since we iterate through nums using a for loop once. The Space complexity is O(1) since we just used variables to store our smallest and second smallest number and did not use data structures like lists.

## 6. Edge cases

- The list becomes fewer than three elements.
- Strictly decreasing numbers.
- Strictly increasing numbers.
- Duplicate numbers.
- Negative numbers.
- Increasing triplet appears near the end of the list.

## 7. Attempts and mistakes

I initially tried to solve the problem with and without dictionaries to log the indices of the numbers and then work my way out by iterating through a for loop. However, both solutions had problems in dealing with storing indices for duplicate numbers especially with dictionaries. I then studies an already available solution and learnt about the greedy method. I then recognised that by monitoring the smallest and second smallest values it is possible to effectively identify an increasing triplet of numbers.
