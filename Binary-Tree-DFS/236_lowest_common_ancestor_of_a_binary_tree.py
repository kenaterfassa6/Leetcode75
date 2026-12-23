class Solution:

    def lowestCommonAncestor(self, root: TreeNode | None, p: TreeNode, q: TreeNode) -> TreeNode | None:

        def dfs(node):

            if node is None:
                return None

            if node == p or node == q:
                return node

            left = dfs(node.left)

            right = dfs(node.right)

            if left and right:
                return node

            if left:
                return left

            return right

        return dfs(root)
