class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        dct = {}
        store = set()
        for i in arr:
            if i in dct:
                dct[i]+=1
            else:
                dct[i] = 1
        for j in dct.values():
            if j not in store:
                store.add(j)
            else:
                return False
        return True
