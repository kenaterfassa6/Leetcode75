
# 1207. Unique Number of Occurrences — Easy — Hash Map / Hash Set

```python
class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        dct = {}
        store = set()

        for i in arr:
            if i in dct:
                dct[i] += 1
            else:
                dct[i] = 1

        for j in dct.values():
            if j not in store:
                store.add(j)
            else:
                return False

        return True
```

<img width="1885" height="910" alt="image" src="https://github.com/user-attachments/assets/0971e54e-d78d-49b3-89bd-9bc60f4a1d01" />


## 1. Problem in my own words:

Given and array of numbers return true if each number in the array has a unique number of occurrences and return false if there is a duplicate number of occurences.

## 2. Key idea / pattern:

I used both hashmaps and sets to find the optimal solution. I used the hashmap to store the occurrences of each number in the hashmap. I used set to check whether the occurrences are unique or not.

## 3. Step-by-step approach:

a. Create a hashmap dct.

b. Create a set store.

c. Iterate through numbers in the array and check if they are in the dictionary or not. If they are, add their occurrence by one, if they are not set the value of that number in the dictionary to 1.

d. Iterate through the values of the dictionary. Add values to store if the number isn’t found in store. Return False if the number is found in store since we found duplicate occurrences.

e. Return True if there are no duplicate occurrences.

## 4. Walkthrough:

Given arr = [1, 2, 2, 1, 1, 3], we first create an empty dictionary dct and an empty set store. After the first loop, our dictionary becomes {1: 3, 2: 2, 3: 1}. Next, we iterate through the values of the dictionary using dct.values(), which gives us the frequencies [3, 2, 1]. We check whether each frequency already exists in store. Since 3 is not in the set, we add it. We do the same for 2 and 1. Since none of the frequencies are repeated, the function returns True.

## 5. Complexity:

The time complexity is O(n) since the first loop takes O(n) time to go through the array and add the occurrences to dct. The second loop takes O(1) time complexity because we’re looking for numbers in a set. That makes our overall time complexity O(n). The space complexity is O(n) since we used a dictionary and a set.

## 6. Edge cases:

The edge cases are when all elements have the same occurrence count, when two or more elements have the same occurrence count, when an array contains only one element, when an array contains only one distinct number and when all elements are distinct.

## 7. Attempts and mistakes:

I attempted this question correctly and my code was accepted on the first try.
