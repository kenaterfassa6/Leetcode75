**2300. Successful Pairs of Spells and Potions — Medium — Binary Search**

```python
class Solution:
    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:
        potions.sort()
        result = []
        for i in spells:
            left = 0
            right = len(potions)-1
            while left<=right:
                mid = (left+right)//2
                if i*potions[mid]>=success:
                    right = mid-1
                else:
                    left = mid+1
            result.append(len(potions)-left)
        return result
```

<img width="1901" height="915" alt="image" src="https://github.com/user-attachments/assets/6417f61d-54c8-4135-afac-8efdde7799ef" />


**1. Problem in my own words:**

For given arrays ‘spells’ and ‘potions’ and integer ‘success’, you are asked to find out how many successful pairs can be made for each spell. A pair is successful if the product of a spell and potion is greater than or equal to ‘success’.

**2. Key idea/pattern:**

I sorted the ‘potions’ array and then applied binary search to find the first potion which could produce a successful pair with a particular spell. As the ‘potions’ array is sorted in ascending order, all of the potions after this first potion will also produce successful pairs with that spell. Therefore, I obtained the number of successful pairs for a spell by subtracting the index of this first successful potion from the total number of potions.

**3. Step-by-step approach:**

1. Sort ‘potions’ in ascending order.

2. Initialise an empty list ‘result’ to hold the number of successful pairs produced for each spell.

3. Loop through each spell in ‘spells’.

4. Initialise variables ‘left’ and ‘right’ as 0 and len(potions)-1 respectively.

5. While ‘left’ is less than or equal to ‘right’ do the following:

6. Compute ‘mid’ as (left + right)//2.

7. If spell * potions[mid] is greater than/equal to ‘success’ then re-assign ‘right’ to be mid-1 (to see whether there is a smaller potion which will produce a successful pair with that spell).

8. Else re-assign ‘left’ to be mid+1 (to search through larger potions).

9. After exiting the loop, re-assign ‘left’ to be len(potions) – left and append this value to ‘result’.

10. Repeat for all spells.

11. Return ‘result’.

**4. Walkthrough:**

For spells = [5, 1, 3] and potions = [1, 2, 3, 4, 5] (note: ‘potions’ is already sorted) and success = 7, initially ‘left’ is 0 and ‘right’ is 4. Mid is then 2 and 53=15 ≥ 7. Therefore, ‘right’ is re-assigned to 1. Next mid is 0 and 51 = 5 < 7 so ‘left’ is re-assigned to 1. Thirdly, mid is 1 and 52 = 10 ≥ 7 so ‘right’ is re-assigned to 0. We then append 5-1 = 4 to ‘result’. For the second spell (1), none of the potions produce a successful pair and ‘left’ eventually becomes 5. Therefore, 5-5 = 0 is appended to ‘result’. For the third spell (3), the first potion which produces a successful pair is at index 2 and so 5-2 = 3 is appended to ‘result’. Our program therefore returns [4, 0, 3].

**5. Complexity:**

As mentioned above, the Time Complexity of this solution is O(m logm + n logm) where m and n represent the number of potions and spells respectively. Sorting ‘potions’ takes O(m logm) time and performing binary search on ‘potions’ for each spell takes O(n logm) time. The Space Complexity of this solution is O(n+m) in the worst case as we have used a list to store the results for n spells and Python’s sorting function may require O(m) extra space. However, binary search only requires O(1) extra space.

**6. Edge cases:**

Some special cases to consider are: (i) no potions produce successful pairs with a particular spell; (ii) all potions produce successful pairs with a particular spell; and (iii) the product of a spell and potion is equal to ‘success’. For case (i), ‘left’ will eventually equal the length of ‘potions’ and 0 will be added to ‘result’. For case (ii), ‘left’ will equal 0 and the length of ‘potions’ will be added to ‘result’. For case (iii), our ‘if’ statement still classifies the pair as successful as we have used the ‘greater than or equal to’ operator.

**7. Attempts and mistakes:**

As I knew how to implement binary search from a previous problem, I used a similar method to solve this problem. However, I recognised that simply finding a successful pair was not sufficient – I needed to find the first potion which produced a successful pair with a spell. I realised that even when a spell and potion produce a successful pair (their product is greater than/equal to ‘success’), I should continue to search to the left of ‘mid’. Furthermore, I recognised that by sorting ‘potions’, I could determine the number of successful pairs for each spell without needing to check each potion.
