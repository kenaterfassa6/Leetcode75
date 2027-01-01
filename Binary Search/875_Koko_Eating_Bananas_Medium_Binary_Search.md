**875. Koko Eating Bananas — Medium — Binary Search**

<img width="1906" height="928" alt="image" src="https://github.com/user-attachments/assets/65d04041-a33f-4afc-8887-58e2da410c6d" />


```python
class Solution:

    def minEatingSpeed(self, piles: list[int], h: int) -> int:

        def check(mid):

            count = 0

            for i in piles:

                count += (i + mid - 1) // mid

            return count <= h

        l = 1

        r = max(piles)

        result = r

        while l <= r:

            mid = (l + r) // 2

            if check(mid):

                result = mid

                r = mid - 1

            else:

                l = mid + 1

        return result
```

**1. Problem in my own words:**

Given an array ‘piles’ (with information about the number of bananas in each pile) and an integer ‘h’ (representing the number of hours available), you are to determine the minimum eating speed (at which Koko can eat bananas) so that she can consume all of the bananas in ‘h’ hours. Note that Koko can only eat from one pile per hour – even if the number of bananas in that pile is less than her eating speed.

**2. Key idea/pattern:**

I performed a Binary Search on the eating speeds (from 1 to the largest number of bananas in any pile). I created a function ‘check()’ to check if Koko can consume all of the bananas in ‘h’ hours at a particular eating speed.

If the number of hours required to consume all of the bananas is less than or equal to ‘h’, then that eating speed is acceptable. However, since we want to identify the minimum acceptable eating speed, I saved that speed in a variable called ‘result’ and then searched for a lower acceptable speed (to the left of ‘mid’). If the number of hours required exceeds ‘h’, then I searched for a higher acceptable speed (to the right of ‘mid’).

**3. Step-by-step approach:**

1. Create a function ‘check()’ and pass in ‘mid’ (a candidate eating speed).

2. Initialise a variable ‘count’ to 0 and then loop through all of the piles. For each pile, add to ‘count’ the number of hours required to consume that pile this is calculated as (i + mid -1)//mid (so that division is rounded up).

3. Return True if ‘count’ is less than or equal to ‘h’.

4. Set ‘l’ to 1, ‘r’ to the maximum value in ‘piles’ and ‘result’ to ‘r’.

5. While ‘l’ is less than or equal to ‘r’:

   a. Calculate ‘mid’.

   b. If check(mid) is True, save ‘mid’ as ‘result’ and set ‘r’ to mid-1 (to search for a lower acceptable speed).

   c. Else, set ‘l’ to mid+1 (to search for a higher acceptable speed).

6. Return ‘result’ – this will give the minimum acceptable eating speed.

**4. Walkthrough:**

piles = [5, 10, 3]; h = 4

| **l** | **r** | **mid** | **Required hours** | **check(mid)** | **Update** | **result** |
| ----- | ----- | ------- | ------------------ | -------------- | ---------- | ---------- |
| 1     | 10    | 5       | 4                  | True           | r = 4      | 5          |
| 1     | 4     | 2       | 10                 | False          | l = 3      | 5          |
| 3     | 4     | 3       | 7                  | False          | l = 4      | 5          |
| 4     | 4     | 4       | 6                  | False          | l = 5      | 5          |

Result = 5.

**5. Complexity:**

Time Complexity is O(n logm) where n is the number of piles and m is the maximum number of bananas in any pile because binary Search has a Time Complexity of O(logm) and ‘check()’ function loops through all of the piles (Time Complexity O(n)). Space Complexity is O(1) since only a small number of variables are used and no extra structures are used.

**6. Edge cases:**

In the case of a single pile, binary search is carried out on the eating speeds to determine the minimum speed at which Koko can consume the single pile of bananas in ‘h’ hours. When Number of hours = number of piles, as Koko must consume each pile in 1 hour, the minimum acceptable eating speed will be given by max(piles). In the case of large number of hours if Koko can consume all of the bananas at 1 banana per hour, then the algorithm will search to the left and ‘result’ will eventually be set to 1.

**7. Attempts and mistakes:**

At first, I did not know how to carry out a Binary Search on the provided array (as it is not sorted). However, I recognised that we carry out a Binary Search on the range of eating speeds rather than on the array.
