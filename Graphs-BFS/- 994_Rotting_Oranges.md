**994. Rotting Oranges — Medium — Graph / BFS**

```python
from collections import deque

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        rows,cols = len(grid),len(grid[0])
        q = deque()
        fresh = 0
        count = 0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j]==2:
                    q.append((i,j))
                elif grid[i][j]==1:
                    fresh += 1
        while q and fresh>0:
            for i in range(len(q)):
                r,c = q.popleft()
                for dr,dc in [(1,0),(-1,0),(0,-1),(0,1)]:
                    row,col = r+dr,c+dc
                    if 0<=row<rows and 0<=col<cols and grid[row][col]==1:
                        grid[row][col] = 2
                        fresh -= 1
                        q.append((row,col))
            count += 1
        if fresh==0:
            return count
        else:
            return -1
```

<img width="1894" height="919" alt="image" src="https://github.com/user-attachments/assets/126b1dcd-919f-4920-be90-5ab7c6179010" />


**1. Problem in my own words:**

Find the least number of minutes that it takes for all fresh oranges to become rotten. A rotten orange will cause neighbouring fresh oranges to become rotten each minute. If there are any fresh oranges that cannot become rotten then return -1.

**2. Key idea/pattern:** 

Similar to the previous problem, I conducted a breadth first search to find out how long it takes for all oranges to become rotten. However, for this problem I added all of the initially rotten oranges to a queue as the rotting process can commence from several different positions at once. I used a variable ‘fresh’ to represent the number of fresh oranges and a variable ‘count’ to represent the number of minutes. Instead of using a set to store positions and avoid re-processing them, I changed the values of fresh oranges (from 1 to 2) once they became rotten.

**3. Step-by-step approach:**

1. Assign the number of rows and columns of a matrix to variables ‘rows’ and ‘cols’ respectively.

2. Initialise an empty queue (q), and set both ‘fresh’ and ‘count’ to 0.

3. Loop through the matrix.

4. If an entry in the matrix has a value of 2 then add its row and column to q.

5. If an entry in the matrix has a value of 1 then add 1 to ‘fresh’.

6. Whilst q is not empty and ‘fresh’ is greater than 0, do the following:

7. For i in range(len(q)), do the following:

8. Remove the first entry from q and assign its row and column to variables r and c.

9. For each of the 4 directions, compute new row and column values.

10. If the computed position lies within the matrix and has a value of 1 (i.e., a fresh orange), then change the value at this position to 2.

11. Subtract 1 from ‘fresh’ and add the newly computed position to q.

12. Increment ‘count’ by 1 after processing all of the oranges at the current level.

13. If ‘fresh’ is 0 then return ‘count’; otherwise, return -1.

**4. Walkthrough:**

For grid = [[2,1,1],[1,1,0],[0,1,1]], (0,0) is in our queue, ‘fresh’ is 6 and ‘count’ is 0. (0,0) is removed from the queue and its neighbours are analysed. Oranges at (1,0) and (0,1) then become rotten and are added to the queue. ‘Fresh’ is reduced to 4 and ‘count’ is increased to 1. In the next iteration of the whilst loop, oranges at (1,1) and (0,2) become rotten and ‘fresh’ and ‘count’ take values of 2 and 2 respectively. In the third iteration of the loop, the orange at (2,1) becomes rotten and there is just 1 fresh orange left. Finally, in the fourth iteration, the orange at (2,2) becomes rotten and ‘fresh’ reaches 0. At this point, the whilst loop stops and 4 is returned by our program.

**5. Complexity:**

The Time Complexity of this solution is O(mn) where m and n are the number of rows and columns of the given matrix. Initially we process all entries of the matrix to determine which oranges are fresh and which are rotten. As mentioned previously, the breadth first search will take at most O(mn) time as each orange will be added to the queue at most once and their 4 neighbouring positions will be analysed. The Space Complexity of this solution is O(mn) as the queue may contain up to mn entries.

**6. Edge cases:** 

There are three special cases to consider: (1) there are no fresh oranges initially, (2) there are fresh oranges but no rotten oranges and (3) some of the fresh oranges cannot be reached by rotten oranges. If there are no fresh oranges then the while loop does not execute and 0 is returned. However, if there are no rotten oranges but there are fresh oranges then the queue will be empty and -1 will be returned. Similarly, if some of the fresh oranges cannot be reached by rotten oranges then the queue will eventually become empty while ‘fresh’ is still greater than 0 and -1 will be returned.

**7. Attempts and mistakes:** 

As I knew how to implement a breadth first search to analyse data on a level-by-level basis from the previous problem, I applied the same method here. However, I needed to recognise that the rotting process can commence from more than one position. Therefore, I added all of the initially rotten oranges to a queue prior to carrying out the breadth first search. Furthermore, I recognised that I did not require a separate set to store positions (to avoid re-processing them) as changing a fresh orange’s value from 1 to 2 will stop it being added to the queue again.
