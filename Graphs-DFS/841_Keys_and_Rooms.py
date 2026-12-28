class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        stack = [0]
        visited = set()
        visited.add(0)
        while stack:
            curr = stack.pop()
            for i in rooms[curr]:
                if i not in visited:
                    visited.add(i)
                    stack.append(i)
        if len(visited)==len(rooms):
            return True
        else:
            return False
