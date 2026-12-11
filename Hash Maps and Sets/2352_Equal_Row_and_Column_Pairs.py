class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        i = 0
        dct = {}
        cols = []
        count = 0
        while i<len(grid):
            lst = []
            for j in grid:
                lst.append(j[i])
            cols.append(lst)
            i+=1
        for g in grid:
            if tuple(g) in dct:
                dct[tuple(g)]+=1
            else:
                dct[tuple(g)]=1
        for c in cols:
            if tuple(c) in dct:
                count += dct[tuple(c)]
        return count

