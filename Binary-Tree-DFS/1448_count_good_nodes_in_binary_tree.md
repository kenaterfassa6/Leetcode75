# 1448. Count Good Nodes in Binary Tree — Medium — Binary Tree / DFS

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

![Uploading image.png…]()

**1. Problem in my own words:** Given a binary tree, return the number of ‘good’ nodes. A node is called good if there are no nodes with larger values along the path from the root to that node.

**2. Key idea / pattern**: I used DFS to explore each node. As I did this, I had a variable containing the largest value seen so far(maxVal). We then compare this with the value of the current node. If the current node has a value greater than or equal to the largest value then it is a good node.

**3.Step-by-step approach:**

a. Create a function that accepts both a node and a maximum value.

b. If the node is None, return 0.

c. Set a variable called count to 0.

d. If the node’s value is greater than, or equal to, maxVal then assign count to 1.

e. Update maxVal to be the maximum of itself and the current node’s value.

f. Check both the left and right sub-trees.

g. Finally return count plus the results from checking both sub-trees.

h. Call this function with the root node and maxVal as root.val.

**4. Walkthrough:** Given the binary tree [3,1,4,3,1,null,5]

- We start at the root which is 3 and set maxVal to 3. Since 3 >= 3, count becomes 1.

- We then move to the left child which is 1. Since 1 < 3, count remains 0 and maxVal remains 3. We move to its left child which is 3. Since 3 >= 3, count becomes 1. Its children are None and so they both return 0.

- We then check the right child of 1, which is also 1. Since 1 < 3, it returns 0. The left subtree therefore returns 1.

- Next, we move to the right child of the root which is 4. Since 4 >= 3, count becomes 1 and maxVal is updated to 4. We then encounter 5. Since 5 >= 4, it is also a good node and returns 1. The right subtree therefore returns 2.

- Finally, we add the count of the root and the values returned by the left and right subtrees, which is 1 + 1 + 2. Therefore, the function returns 4.

**5. Complexity:** O(n) time as each node is visited once. O(h) space where h is the height of the tree due to the recursion.

**6. Edge cases:** If the tree has only one node, the root is compared with itself, so count becomes 1. If all nodes have the same value, every node is counted as a good node because we use >= to compare the current node's value with maxVal.

**7.Attempts and mistakes:** I struggled to recognize that when looking at a particular node we should compare it with the maximum value along the path from the root to that node rather than comparing it with the overall maximum value for the whole tree. Once I recognized this, the problem became much easier to solve.
