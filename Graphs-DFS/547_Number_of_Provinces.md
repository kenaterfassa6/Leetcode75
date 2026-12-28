**547. Number of Provinces — Medium — Graph / DFS**

```python
class Solution:
    def findCircleNum(self, isConnected: list[list[int]]) -> int:
        checked = set()
        count = 0
        for i in range(len(isConnected)):
            if i not in checked:
                count += 1
                stack = [i]
                checked.add(i)
                while stack:
                    curr = stack.pop()
                    for j in range(len(isConnected)):
                        if isConnected[curr][j]==1 and j not in checked:
                            checked.add(j)
                            stack.append(j)
        return count
```

<img width="1907" height="916" alt="image" src="https://github.com/user-attachments/assets/5eb1d36c-9fbf-417b-9b89-c274beacb361" />


**1. Problem in my own words:**

Given information on which cities are connected to each other, find how many provinces there are. A province consists of cities that are either directly or indirectly connected.

**2. Key idea/pattern:**

As with the last problem I employed a stack to hold cities requiring further investigation and a ‘checked’ set to ensure that cities were not re-examined. Each time I came across a city which was not present within ‘checked’, I increased the count by 1 and then investigated all cities connected to this city – as they are part of the same province.

**3. Step-by-step approach**

1. Construct an empty ‘checked’ set.

2. Initialise a variable (count) to 0 – this will hold the number of provinces.

3. For each city…

4. If that city is not in ‘checked’ then increase count by 1.

5. Construct a stack with that city and add it to ‘checked’.

6. If the stack is not empty do the following…

7. Remove the final item from the stack and assign it to a variable (curr).

8. For each item in the row relating to ‘curr’ in the matrix…

9. If isConnected[curr][j] is 1 and j is not in ‘checked’ then add j to both the stack and ‘checked’.

10. Continue in this way until all cities have been processed.

11. Return the value of count.

**4. Walkthrough:**

For example, given that isConnected = [[1,1,0],[1,1,0],[0,0,1]] we initially have an empty ‘checked’ set and count is 0. As city 0 is not in ‘checked’ we increase count by 1 and add city 0 to both the stack and ‘checked’. We then remove city 0 from the stack and look at its row. As city 1 is also connected to city 0 and is not in ‘checked’ we add it to both the stack and ‘checked’. Next we remove city 1 from the stack however, as all cities connected to it have already been added to ‘checked’, we exit the while loop. For the next iteration of the outer loop, city 1 is ignored as it is already in ‘checked’. For the last iteration, city 2 is not in ‘checked’ so again we increase count by 1 and add city 2 to both the stack and ‘checked’. We then remove city 2 from the stack. As city 2 is not connected to any other cities the stack becomes empty. Finally, 2 is returned as the number of provinces.

**5. Complexity:**

As mentioned above, the time complexity is O(n²) where n is the number of cities. For each city, we check all n entries in its row within the matrix – resulting in a total of n² items being examined. The space complexity is O(n) as both a stack and a set may be used to hold up to n cities.

**6. Edge Cases:**

There are three key edge cases to consider – when there is just one city; when all cities are connected to each other; and when no cities are connected to any other cities. If there is just one city then count is increased once and so 1 is returned. Should all cities be connected then during the initial DFS all cities are added to ‘checked’ and the remaining outer loop iterations are bypassed – again 1 is returned. However, if no cities are connected to any others then count is increased for each city as each constitutes a separate province.

**7. Attempts and mistakes:**

As I knew how to implement DFS using both a stack and a set (from the last problem), I used an analogous method. I recognised that if I increased count within the while loop then I would be counting cities (rather than provinces). Thus, I only increased count when coming across a city (within the outer for loop) which was not already present in ‘checked’.
