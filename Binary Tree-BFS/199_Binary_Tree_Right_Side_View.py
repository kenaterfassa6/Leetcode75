class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> list[int]:
        result = []
        if root == None:
            return result
        level = [root]
        while level:
            result.append(level[-1].val)
            lst = []
            for i in level:
                if i.left:
                    lst.append(i.left)
                if i.right:
                    lst.append(i.right)
            level = lst
        return result
