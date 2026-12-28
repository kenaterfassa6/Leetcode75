**1466. Reorder Routes to Make All Paths Lead to the City Zero — Medium — Graph / DFS**

```python
class Solution:
    def minReorder(self, n: int, connections: list[list[int]]) -> int:
        dct = {}
        for i in range(n):
            dct[i] = []
        for a,b in connections:
            dct[a].append((b,1))
            dct[b].append((a,0))
        stack = [0]
        checked = set()
        checked.add(0)
        count = 0
        while stack:
            curr = stack.pop()
            for city,direction in dct[curr]:
                if city not in checked:
                    count += direction
                    checked.add(city)
                    stack.append(city)
        return count
```
<img width="1882" height="922" alt="image" src="https://github.com/user-attachments/assets/cb798771-2f32-4a9f-87bc-91756723c413" />


**1. Problem in my own words:**

We are given n cities and a set of one-way roads between them and asked to find the least number of roads that must be reversed to ensure that every city can reach city 0.

**2. Key idea/pattern:**

As for the previous problem I performed a depth-first search using both a stack and a set (to keep track of visited cities). To take into account the one-way nature of the roads, I produced another dictionary to hold both ways that cities are connected – for each city ‘a’ I added entries for both (a,b) and (b,a). For each entry, the second part of the pair indicates if a road must be reversed (1) or not (0) when travelling from city 0. These were then used to update a variable which kept track of the number of roads to be reversed.

**3. Step-by-step approach:**

1. Set a new empty dictionary – call it ‘dct’.

2. For each of the n cities, add an empty list to ‘dct’.

3. For each connection, add both (b, 1) to ‘dct[a]’ and (a, 0) to ‘dct[b]’.

4. Set up a stack and add city 0 to it.

5. Also set up a set and add city 0 to this set.

6. Set a variable ‘count’ to 0 – this will be used to record how many roads must be reversed.

7. If the stack is not empty perform the following steps:

8. Remove and save the final item from the stack as ‘curr’.

9. For each entry in ‘dct[curr]’, identify the cities that are connected to ‘curr’ and the associated reverse information.

10. For any city not already in the set, add the associated reverse information to ‘count’ and also add both the city and the city to the set and stack.

11. Repeat until the stack is empty.

12. Output ‘count’.

**4. Walkthrough:**

For example, given n = 6 and connections [[0,1],[1,3],[2,3],[4,0],[4,5]], we first form a dictionary which contains both ways that cities are connected – together with information regarding whether roads need to be reversed. Initially our stack holds just city 0 and ‘count’ is set to 0. City 0 is then removed from the stack and both cities 1 (with reverse information 1) and 4 (with reverse information 0) are identified. Both cities are then added to both the stack and set and ‘count’ is updated to 1. Next, city 4 is removed from the stack and city 5 (with reverse information 1) is recognised. Again both city 5 and the reverse information are added to both the stack and set and ‘count’ is updated to 2. Then, city 5 is removed from the stack – however, its only connected city has already been added to the set and so nothing is added. Next, city 1 is removed from the stack and city 3 (with reverse information 1) is recognised. ‘count’ is now updated to 3. City 3 is then removed from the stack and city 2 (with reverse information 0) is recognised – ‘count’ remains at 3. Finally, city 2 is removed from the stack and since its connected city has already been added to the set, the stack is emptied and our program outputs 3.

**5. Complexity**

As mentioned above, both the creation of the dictionary (which takes O(n) time since there are n-1 roads) and the depth-first search (which also takes O(n) time – each city is analysed once and all of its connections examined) result in a Time Complexity of O(n). Similarly, the Space Complexity is O(n) as extra structures – namely the dictionary, stack and set – are used and each of these take up space proportional to n.

**6. Edge Cases:**

There are three key edge cases: firstly where all roads are already pointing towards city 0 (so our program returns 0 as no roads need to be reversed); secondly where all roads point away from city 0 (so our program returns n-1 as all roads must be reversed) and thirdly where there are just two cities. For the latter case our program will return 0 or 1, depending on whether the road between the two cities points towards or away from city 0.

**7. Attempts and mistakes:**

As mentioned earlier, I knew how to conduct a depth-first search using both a stack and set – as required for the previous problem – and so applied the same method. At first I struggled to realise how to explore cities and recognise which roads required reversing. However, I realised that by adding both (a,b) and (b,a) to my dictionary (with appropriate reverse information) I could explore all cities from city 0 and recognise which roads needed to be reversed.not in ‘visited’.
