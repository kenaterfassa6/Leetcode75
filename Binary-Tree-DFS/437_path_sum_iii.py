class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:

        def check(node, target):
            if node is None:
                return 0

            count = 0

            if node.val == target:
                count = 1

            count += check(node.left, target - node.val)
            count += check(node.right, target - node.val)

            return count

        if root is None:
            return 0

        return check(root, targetSum) + self.pathSum(root.left, targetSum) + self.pathSum(root.right, targetSum)
