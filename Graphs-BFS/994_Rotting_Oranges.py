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
