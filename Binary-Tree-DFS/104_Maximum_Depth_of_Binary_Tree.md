# 104. Maximum Depth of Binary Tree — Easy — Binary Tree / DFS

```python
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if root is None:
            return 0

        left = self.maxDepth(root.left)
        right = self.maxDepth(root.right)

        return 1 + max(left, right)
```

<img width="1905" height="917" alt="image" src="https://github.com/user-attachments/assets/054cccf1-0441-4c37-939b-45473110bb45" />

**1. Problem in my own words:**

Given a binary tree return the maximum depth it can go if we traverse through the entire tree.

**2. Key idea / pattern:**

I computed the maximum depth for both left and right sub-trees recursively. Then I returned the larger of these two values by adding one.

**3. Step-by-step approach:**

a. If root is None, return 0.

b. Determine the left and the right sub-trees by recursively going through the root.left and root.right.

c. Return 1+ max(left,right).

**4. Walkthrough:**

Given the binary tree:

```text
    3
   / \
  9   20
     / \
    15  7
```

The recursion part is used to process the null nodes and returns 0. Nodes 9, 15 and 7 each return 1. Node 20 returns 1 + max(1,1) = 2. Finally, node 3 returns 1 + max(1, 2) = 3 – giving a maximum depth of 3.

**5. Complexity:**

The time complexity is O(n) since we accessed the tree nodes only once. The space complexity is O(h) since the recursion stack holds a maximum of h elements.

**6. Edge cases:**

In the case of an empty tree since the root is None the program returns 0. In the case of a single node tree, the program returns 1 because there are no children.

**7. Attempts and mistakes:**

I forgot to set the when “root is None” condition which made my program turn into an infinite loop of recursive calls. I then fixed it by setting the condition at the beginning of my program.
