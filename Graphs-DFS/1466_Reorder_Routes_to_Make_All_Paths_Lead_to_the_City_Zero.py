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
