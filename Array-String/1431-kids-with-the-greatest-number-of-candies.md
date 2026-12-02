# 1431. Kids With the Greatest Number of Candies — Easy — Array / String

---

## Accepted Code

```python
class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        greatestnum = max(candies)
        result = []
        for i in candies:
            if i+extraCandies >= greatestnum:
                result.append(True)
            else:
                result.append(False)
        return result
```

---

## Proof of Acceptance

<img width="975" height="474" alt="image" src="https://github.com/user-attachments/assets/61f2b14c-e697-474d-9b2b-2a133e51e8d3" />

---

## 1. Problem in my own words

Given a list of childrens’ current candy quantities, and an added amount of candy, identify which children (if any) would then have the most, or shared most, candy.

## 2. Key idea / pattern

I stored the maximum of the list inside a variable. I then iterated through the list and added the extra candy and compared it with the stored maximum to evaluate whether it’s the greatest quantity from the list or not.

## 3. Step-by-step approach

1. Store the largest value from the array of childrens’ candy values.
2. Initialize an empty results list to store the values.
3. Use a for loop to iterate the array.
4. Add the given value of extraCandies to their candy amount.
5. Check if this updated figure is larger than or equal to the maximum.
6. If it is, append True to the results list.
7. Else, append False.
8. Output the results list.

## 4. Walkthrough

With a list of [2, 3, 5, 1, 3] and 3 extra candies, we initially find the child who has the most amount of candies by using max(candies). This finds that the maximum amount is 5. Next, for every child, 3 extra candies are added to their current count. These values are then analyzed and are found to be 5, 6, 8, 4 and 6. Each of these values is then compared with the maximum amount of 5. This results in the boolean values: True, True, True, False, True. Consequently, the function outputs [True, True, True, False, True].

## 5. Complexity

Time complexity becomes O(n) since storing the maximum takes linear time and iterating in a loop takes linear time too. The Space complexity becomes O(n) since it stores the result after going through the loop n times.

## 6. Edge cases

Firstly if there is just 1 child, they will always have the most amount of candies after being given additional ones. Furthermore, if each child has the same quantity of candies to start with then again, they will all have the most amount of candies once given the extra ones. Finally, if no extra candies are given (extraCandies = 0), then the function identifies which children already have the most amount of candies.

## 7. Attempts and mistakes

I used lowercase true and false initially when appending Boolean values to the result list. Since Python requires True and False with capital first letters, my code threw a reference error saying "true is not defined".
