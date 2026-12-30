# 374. Guess Number Higher or Lower — Easy — Binary Search

```python
class Solution:
    def guessNumber(self, n: int) -> int:
        left = 1
        right = n

        while left <= right:
            mid = (left+right)//2
            res = guess(mid)

            if res == 0:
                return mid
            elif res == -1:
                right = mid-1
            else:
                left = mid+1
```

![Uploading image.png…]()


## 1. Problem in my own words:

Given an integer n, you are to find a number (between 1 and n) using a function called ‘guess()’. This function will tell you if the guessed number is greater than, less than or equal to the required number.

## 2. Key idea/pattern:

As the ‘guess()’ function can be used to identify which half of a given range contains the required number, I implemented a Binary Search method. By changing left and right values, the range is approximately halved at each stage of the algorithm until the required number is located.

## 3. Step-by-step approach:

1. Set left = 1 and right = n.
2. While left is less than or equal to right…
3. Compute mid = (left + right)//2.
4. Obtain the result of calling guess(mid), and store this value in res.
5. If res is 0 then return mid.
6. If res is -1 then assign right = mid-1.
7. Otherwise, assign left = mid+1.

## 4. Walkthrough:

For n = 10 and required number = 6, initially left = 1 and right = 10. After the first stage of the algorithm, mid = 5 and guess(5) returns 1 – therefore left is changed to 6. For the second stage, mid = 8 and guess(8) returns -1 – so right is changed to 7. For the third stage, mid = 6 and guess(6) returns 0. 6 is then returned.

## 5. Complexity:

The time complexity of this algorithm is O(log n) as the range is approximately halved at each stage of the algorithm. The space complexity is O(1) as only a small number of variables are utilised and no extra structures are used.

## 6. Edge cases:

The edge cases include when n = 1, or the required number is 1 or n. When n = 1, the required number is returned during the first iteration. When the required number is 1 or n, these cases are handled by initially setting left to 1 and right to n and allowing the while loop to continue to execute even when left and right have the same value.

## 7. Attempts and mistakes:

As mentioned earlier, I did not check all numbers (from 1 to n) to find the required number – this would result in O(n) time complexity. Instead, I implemented a Binary Search to effectively narrow down the range of numbers. Changing left and right to mid+1 and mid-1 respectively (rather than mid) helped to ensure that the same number was not repeatedly checked.
