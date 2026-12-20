class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        lst1 = []
        lst2 = []

        def check(rootcheck, lst):
            if rootcheck is None:
                return

            if rootcheck.left is None and rootcheck.right is None:
                lst.append(rootcheck.val)
                return

            check(rootcheck.left, lst)
            check(rootcheck.right, lst)

        check(root1, lst1)
        check(root2, lst2)

        return lst1 == lst2
