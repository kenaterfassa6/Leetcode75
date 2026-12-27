class Solution:
    def maxLevelSum(self, root: Optional[TreeNode]) -> int:
        level = [root]
        maxsum = root.val
        result = 1
        count = 1
        while level:
            lst = []
            totalsum = 0
            for i in level:
                totalsum += i.val
                if i.left:
                    lst.append(i.left)
                if i.right:
                    lst.append(i.right)
            if totalsum > maxsum:
                maxsum = totalsum
                result = count
            level = lst
            count += 1
        return result
