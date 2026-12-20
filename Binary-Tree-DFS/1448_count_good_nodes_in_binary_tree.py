class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        def dfs(node, maxVal):
            if node is None:
                return 0

            count = 0

            if node.val >= maxVal:
                count = 1

            maxVal = max(maxVal, node.val)

            left = dfs(node.left, maxVal)
            right = dfs(node.right, maxVal)

            return count + left + right

        return dfs(root, root.val)
