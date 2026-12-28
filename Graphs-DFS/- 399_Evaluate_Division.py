class Solution:
    def calcEquation(self, equations: list[list[str]], values: list[float], queries: list[list[str]]) -> list[float]:
        store = {}
        result = []
        for i in range(len(equations)):
            x,y = equations[i]
            if x not in store:
                store[x] = []
            if y not in store:
                store[y] = []
            store[x].append((y,values[i]))
            store[y].append((x,1/values[i]))

        def search(x,y):
            if x not in store or y not in store:
                return -1.0
            stack = [(x,1)]
            visited = set()
            visited.add(x)
            while stack:
                node,num = stack.pop()
                if node==y:
                    return num
                for j,k in store[node]:
                    if j not in visited:
                        visited.add(j)
                        stack.append((j,num*k))
            return -1.0

        for a,b in queries:
            result.append(search(a,b))
        return result
