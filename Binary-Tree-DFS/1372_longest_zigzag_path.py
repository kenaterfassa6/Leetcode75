class Solution:
    def longestZigZag(self, root: TreeNode | None) -> int:

        longest = 0

        def dfs(node, left, right):
            nonlocal longest

            if node is None:
                return

            longest = max(longest, left, right)

            dfs(node.left, right + 1, 0)
            dfs(node.right, 0, left + 1)

        dfs(root, 0, 0)

        return longest
