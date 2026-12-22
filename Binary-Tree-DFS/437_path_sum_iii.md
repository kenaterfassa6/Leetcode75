# 437. Path Sum III — Medium — Binary Tree / DFS

```python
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
```
<img width="1892" height="926" alt="image" src="https://github.com/user-attachments/assets/e19ea6ee-30ea-4d98-864f-88efebc82222" />


## 1. Problem in my own words:

Given a binary tree and an integer targetSum, return the number of paths where the sum of node values equals targetSum.

## 2. Key idea / pattern:

The main idea I used is DFS and recursion. I used a helper function check that can go traverse through the tree to count the number of combinations of nodes that add up to target. In the function we subtract the current node’s value from the target. Our count variable increases when the current node value is equal to the target value. We finally return the value of check at that current node along with the recursive function for the root.left and root.right.

## 3. Step-by-step approach:

a. Define a helper function check with arguments node and target.

b. If the node is None return 0.

c. Set a count variable to 0.

d. If the current node value is equal to the target, update count to 1.

e. Increment the count variable’s value by recursively calling the helper function on the left and right nodes along with the subtracted targets.

f. Return count.

g. Exit the helper function and check if the root is None in which case you return 0.

h. Return the check function with the root and target as arguments along with the recursive function call of pathSum on the left and the right roots.

## 4. Walkthrough:

Given the binary tree below with targetSum = 3

```text
       1
      / \
     2   3
```

- check(1, 3) → No match. Count = 0.
- check(2, 2) → Match. Count = 1.
- check(3, 2) → No match. Return 0.
- check(1, 3) returns 1.
- pathSum(2, 3) → No valid path. Return 0.
- pathSum(3, 3) → Match. Return 1.

**Final result:** 1 + 0 + 1 = 2

The two valid paths are 1 → 2 and 3.

## 5. Complexity:

The time complexity is O(n2) because our helper function check goes through the tree starting from the node its given. Since we use the check helper function for all nodes the complexity becomes quadratic since we visit the same nodes repeatedly. The space complexity becomes O(h) since the recursive calls use a space proportional to the height of the tree. In the worst case if the tree is skewed it becomes O(n) since all n recursive calls become active at the same time.

## 6. Edge cases:

In the case of an empty tree the program returns 0 because there are no paths. In the case of a single node tree, If the node's value equals the target, check() sets count = 1. Otherwise, it returns 0.

## 7. Attempts and mistakes:

I initially called the check function on the root and forgot to recursively call pathSum on the left and the right node. My program was wrong since it only found the count of paths starting from the root only. I fixed it by adding recursive function calls of pathSum on both the left and right root nodes.
