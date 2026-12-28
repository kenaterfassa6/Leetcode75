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
