# 236. Lowest Common Ancestor of a Binary Tree — Medium — Binary Tree / DFS

```python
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
```

![Uploading image.png…]()


**1. Problem in my own words:** Given a binary tree and two nodes p and q, write a program to determine the lowest common ancestor (one which is closest to both nodes) for these two nodes.

**2. Key idea/pattern:** I used a depth first search to explore both the left and right parts of a binary tree. If both left and right return nodes then I return the current node as this will be the lowest common ancestor. If just one side returns a node then I return that node.

**3. Step by step approach**

a. Define a function called ‘dfs’ which takes in a node.

b. If the node is None then return None.

c. If the node is equal to either p or q then return this node.

d. Recursively explore the left and right sub trees and save the returned values in variables called left and right respectively.

e. If both left and right are non-None then return the current node.

f. Otherwise if left is non-None then return left.

g. Otherwise return right.

h. Finally return the result of calling dfs with root as the input.

**4. Walkthrough**

Consider the following binary tree where p=6 and q=4:

```text
        3
       / \
      5   1
     / \
    6   4
```

We start by exploring the left-hand side of node 3.

At node 5 we explore both the left and right sub-trees.

Node 6 is found on the left and node 4 on the right. As both nodes are found, we return node 5.

Back at node 3, left is set to 5 and right is None. Therefore, node 5 is returned – and is the solution.

**5. Complexity**

As each node in the tree is visited once the time complexity of this solution is O(n). The space taken by the program depends on the height of the tree and so is O(h); however, in the worst-case scenario this becomes O(n).

**6. Edge Cases**

For an empty tree, None is returned. Should one node be an ancestor of the other then the ancestor (which will be equal to either p or q) is returned.

**7. Attempts and mistakes**

Initially I struggled to recognise how many times I would require recursion within my programme. To help me recognise this, I produced some examples.
