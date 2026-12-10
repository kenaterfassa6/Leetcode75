class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        set1 = set(nums1)
        set2 = set(nums2)
        ans1 = []
        ans2= []
        result = [ans1,ans2]

        for i in set1:
            if i not in set2:
                ans1.append(i)
            
        for j in set2:
            if j not in set1:
                ans2.append(j)
        return result
