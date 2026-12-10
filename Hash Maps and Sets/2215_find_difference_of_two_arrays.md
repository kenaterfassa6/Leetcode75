
# 2215. Find the Difference of Two Arrays — Easy — Hash Set

```python
class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        set1 = set(nums1)
        set2 = set(nums2)
        ans1 = []
        ans2 = []
        result = [ans1, ans2]

        for i in set1:
            if i not in set2:
                ans1.append(i)

        for j in set2:
            if j not in set1:
                ans2.append(j)

        return result
```

<img width="1915" height="906" alt="image" src="https://github.com/user-attachments/assets/9a408d33-d03b-438a-b24a-d3fb510cf39c" />


## 1. Problem in my own words:

Given two arrays, return an array containing the unique numbers found in the 1st and the 2nd array respectively.

## 2. Key idea / pattern:

I used sets since I wanted to remove the duplicates out of the way and also to me more time efficient when searching. I then checked whether each elements in each sets are unique and appended them in their respective arrays ans1 and ans2.

## 3. Step-by-step approach:

a. Change the given arrays num1 and num2 into set1 and set2 respectively.

b. Create 2 empty arrays that will store the unique numbers(ans1 and ans2).

c. Create a result array that contains both ans1 and ans2 as elements.

d. Iterate through the first set and append unique numbers into ans1.

e. Iterate through the second set and append unique numbers into ans2.

f. Return the result.

## 4. Walkthrough:

Given nums1 = [1, 2, 3] and nums2 = [2, 4, 6], we first convert both arrays into sets. We then iterate through set1 and check whether each element exists in set2. Since 1 and 3 are not present in set2, we append them to ans1. However, 2 exists in both sets, so we skip it. Next, we iterate through set2 and check whether each element exists in set1. Since 4 and 6 are not present in set1, we append them to ans2, while skipping 2 because it exists in both sets. Finally, we return result, which contains both lists: [[1, 3], [4, 6]].

## 5. Complexity:

The time complexity is O(n+m), where n is the length of the first array and m is the length of the second array. This is because we used for loops to check whether an element is unique or not. The space complexity is O(n + m) because we create two sets to store the unique elements from both arrays and two result lists to store the differences.

## 6. Edge cases:

The edge cases are when there is duplicate elements in either array, identical arrays, no common elements, negative numbers and arrays containing only one element.

## 7. Attempts and mistakes:

Initially, in my second loop, I mistakenly appended the elements to ans1 instead of ans2. I also forgot to include the return statement.
