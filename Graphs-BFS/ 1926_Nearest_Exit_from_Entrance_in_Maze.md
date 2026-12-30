**1926. Nearest Exit from Entrance in Maze — Medium — Graph / BFS**

```python
from collections import deque

class Solution:
    def nearestExit(self, maze: list[list[str]], entrance: list[int]) -> int:
        rows,cols = len(maze),len(maze[0])
        start = tuple(entrance)
        q = deque([start])
        res = 0
        visit = set([start])
        while q:
            for i in range(len(q)):
                r,c = q.popleft()
                if [r,c]!=entrance and (r==0 or c==0 or r==rows-1 or c==cols-1):
                    return res
                for dr,dc in [(1,0),(-1,0),(0,-1),(0,1)]:
                    row,col = r+dr,c+dc
                    if 0<=row<rows and 0<=col<cols and maze[row][col]=="." and (row,col) not in visit:
                        q.append((row,col))
                        visit.add((row,col))
            res += 1
        return -1
```

<img width="1898" height="923" alt="image" src="https://github.com/user-attachments/assets/26566fda-4563-44e6-ad63-954da32a0368" />


**1. Problem in my own words:**

For a given maze and a given entry point into the maze, determine the least number of steps required to get to the closest exit. If there is no way to get to an exit then return -1. Note that the entry point is not recognised as an exit.

**2. Key idea/pattern:**

To identify the shortest route from the entry point to an exit I implemented a breadth first search. A queue was used to hold locations to be explored and a set was used to record locations which had already been explored – so as not to explore them more than once. At each stage I explored all 4 potential adjacent locations. Additionally, I used a variable (res) to count the steps made from the entry point.

**3. Step-by-step approach:**

1. Read in and save the number of rows and columns of the maze.

2. Convert the entry point to a tuple and save to a variable (start).

3. Construct a queue initialised with start.

4. Set res to 0 and generate a set (visit) initialised with start.

5. While the queue is non-empty continue processing.

6. For each location at the current level, process them using a for loop with range(len(q)).

7. Pop the first item from the queue and save the row and column values as r and c.

8. If this location lies on the edge of the maze and is not the entry point then return res.

9. For each of the 4 possible directions, compute new row and column values.

10. Determine if the new location is both inside the maze and not a wall. Also confirm that this location has not already been added to the set (visit).

11. If all of the above be true then add the new location to both the queue and the set.

12. After processing all locations at the current level, increase res by 1.

13. If the while loop finish without identifying an exit then return -1.

**4. Walkthrough:**

For example, given maze = [["+","+","." ,"+"],[".",".",".","+"],["+","+","+","."]] and entrance = [1,2], our queue initially holds (1,2) and the set (visit) also holds (1,2). We then pop (1,2) from the queue. As this is the entry point it cannot be recognised as an exit. We then explore the 4 surrounding locations. Going down takes us to (2,2) which is a wall. Going up takes us to (0,2) an unexplored, open location which is then added to both the queue and set. Going left takes us to (1,1) which is also added to both. Going right takes us to (1,3) – a wall. Following the first execution of the external while loop res is increased to 1. Next, (0,2) is popped from the queue. As its row is 0 and it is not the entry point we recognise it as an exit and so return 1 from our program.

**5. Complexity:**

Both the time and space complexity are O(mn) where m is the number of rows and n the number of columns in the maze. This is as, in the worst case, we process each location in the maze once and examine the 4 surrounding locations. Similarly, additional data structures (queue and set) are used to hold information regarding locations in the maze and so the space required is also O(mn) in the worst case.

**6. Edge Cases:**

Three key edge cases are: (i) when there are no reachable exits (leading to an empty queue and -1 being returned); (ii) where the entry point is on the edge of the maze (and is therefore not recognised as an exit by our program due to the if statement which checks whether the current location differs from the entry point); and (iii) where an exit is next to the entry point. For case (iii) our program returns 1 as such an exit is recognised during the second execution of the while loop.

**7. Attempts and mistakes:**

At first I struggled to realise how to count the steps taken to explore various locations in the maze. However, I recognised that by using range(len(q)) inside the while loop I could process all locations at the same ‘distance’ from the entry point prior to increasing the value of res. I also recognised that I should verify that new locations were within the maze prior to attempting to access them – to avoid generating an IndexError.
