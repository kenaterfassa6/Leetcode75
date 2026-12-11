# 2352. Equal Row and Column Pairs — Medium — Hash Map

## Python Solution

```python
class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        i = 0
        dct = {}
        cols = []
        count = 0

        while i < len(grid):
            lst = []
            for j in grid:
                lst.append(j[i])
            cols.append(lst)
            i += 1

        for g in grid:
            if tuple(g) in dct:
                dct[tuple(g)] += 1
            else:
                dct[tuple(g)] = 1

        for c in cols:
            if tuple(c) in dct:
                count += dct[tuple(c)]

        return count
```
<img width="1883" height="931" alt="image" src="https://github.com/user-attachments/assets/03861613-b7b4-4fb0-a924-fd2a2083fdd0" />

## 1. Problem in my own words:

Given a grid representing the rows of a matrix, determine the number of matching pairs of rows and columns that exist in the matrix.

## 2. Key idea / pattern:

Since the list of rows is already given in the grid, I created an array called cols to store the list of columns. I then used a dictionary to store the frequency of the rows using the tuple data structure. Finally, I iterated through the cols to find if there is a match.

## 3. Step-by-step approach:

a. Create an empty dictionary dct to store the frequency of the rows.

b. Create an empty dictionary cols to store the list of columns of the matrix.

c. Set a variable count to 0 and i to 0 (to initialize the while loop).

d. Append the list of columns to cols using two nested loops: while loop in the outermost part and for loop in the nested part.

e. Store the frequencies of the rows in the dct by changing the list of rows to tuple data structure.

f. Iterate through cols to check if a column is found in the dct already, in which case we increment the count to dct[tuple(c)].

g. Return count.

## 4. Walkthrough:

Given a 3 × 3 grid where all the elements are 1, I first create a dictionary to store the frequency of each row. Since all three rows are identical, [1, 1, 1] appears three times, so the dictionary stores its frequency as 3. Next, I extract each column from the grid and compare it with the rows stored in the dictionary. Since all three columns are also [1, 1, 1], each column matches all three rows. Therefore, for every matching column, I add the frequency of the matching row (3) to my count. After checking all three columns, the total number of equal row-column pairs is 9.

## 5. Complexity:

The time complexity is O(n2) because we used nested loops in the first part to create a list of columns in the matrix. While the other operations like searching in the dictionary are O(n), we take the bigger time. The space complexity becomes O(n2) because in creating the cols list for columns we take n2 space for a square matrix. The same goes for the dictionary: we store n keys with n elements, which makes the space n2.

## 6. Edge cases:

The edge cases are an empty grid, single-element grid, when all rows and columns identical, when no matching pairs exist, duplicate rows, duplicate columns and multiple matching row-column pairs.

## 7. Attempts and mistakes:

I initially tried using lists as keys for the dictionary but that attempt failed because lists are unhashable types and cant be used as keys for a dictionary. I then used tuples to fix this problem.
