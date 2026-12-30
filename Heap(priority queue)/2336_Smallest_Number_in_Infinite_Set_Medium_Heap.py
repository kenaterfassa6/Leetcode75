import heapq

class SmallestInfiniteSet:

    def __init__(self):
        self.heap = []
        self.checked = set()
        self.curr = 1

    def popSmallest(self) -> int:
        if self.heap:
            num = heapq.heappop(self.heap)
            self.checked.remove(num)
            return num
        num = self.curr
        self.curr += 1
        return num

    def addBack(self, num: int) -> None:
        if num < self.curr and num not in self.checked:
            heapq.heappush(self.heap, num)
            self.checked.add(num)
