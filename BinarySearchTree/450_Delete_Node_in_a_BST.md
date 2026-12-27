**450. Delete Node in a BST — Medium — Binary Search Tree / Recursion**

```python
class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        if not root:
            return None
        if key<root.val:
            root.left = self.deleteNode(root.left,key)
        elif key>root.val:
            root.right = self.deleteNode(root.right,key)
        else:
            if not root.left:
                return root.right
            if not root.right:
                return root.left
            curr = root.right
            while curr.left:
                curr = curr.left
            root.val = curr.val
            root.right = self.deleteNode(root.right,curr.val)
        return root
```

<img width="1883" height="912" alt="image" src="https://github.com/user-attachments/assets/099386ca-2358-4f2d-ab8a-865f85fe0bd8" />


**1. Problem in my own words:**

Given a binary search tree and a key value, delete the node with the specified key value and return the root node of the modified binary search tree – ensuring that the tree continues to satisfy the conditions of a binary search tree.

**2. Key idea/pattern:**

To solve this problem I used recursion along with the properties of a binary search tree to locate the node for deletion. There are three scenarios to consider when deleting a node – (i) nodes with no children, (ii) nodes with just one child and (iii) nodes with two children. For nodes with no children or one child, I returned either the single child (or None) of that node. For nodes with two children I replaced the value of that node with the minimum value in its right sub-tree and then recursively deleted the node (that contained the minimum value) from the right sub-tree.

**3. Step-by-step approach**

a. Check if the root is None and return None in this instance.

b. If the key value is less than the root value then make a recursive call to deleteNode using the left sub-tree. Assign the result of this call to root.left.

c. Similarly, if the key value is greater than the root value then make a recursive call to deleteNode using the right sub-tree. Assign the result of this call to root.right.

d. If the key value is the same as the root value then check for the presence of left and/or right children.

e. Should there be no left child then return root.right.

f. Should there be no right child then return root.left.

g. For nodes with both left and right children, define a variable called curr which initially refers to root.right. 

h. Then traverse through the left-hand side of curr to locate the minimum node in the right sub-tree. Assign root.val to curr.val. 

i. Finally, make a recursive call to deleteNode to remove the original node (which contained curr.val) from the right sub-tree and assign the result to root.right. Return root.

**4. Walkthrough**

For example, given root = [5,3,6,2,4,null,7] and key = 3, initially the root node has a value of 5. As 3 is less than 5, we make a recursive call to deleteNode using the left sub-tree as the new root. For this second call the root node has a value of 3 – the same as the key. As both left and right children exist for this node we locate the minimum value in its right sub-tree – which is the value 4. As node 4 does not have a left child we assign root.val to 4. We then make another recursive call to deleteNode to remove the original node 4 from the right sub-tree (to prevent duplicate values). As node 4 does not have any children None is returned and assigned to root.right. Finally, the root of the modified tree [5,4,6,2,null,null,7] is returned.

**5. Complexity**

As we navigate through a tree to locate and then delete a node, the Time Complexity of this solution is O(h) where h represents the height of the tree. For a well-balanced tree the Time Complexity will be O(log n) but in the worst case it will be O(n). The space complexity is O(h) due to the extra space used for storing the recursive calls – which may become O(n) in the worst case.

**6. Edge Cases**

There are three key edge cases to consider – where the key does not exist within the tree, where the node to be deleted does not have any children and where a node only has one child. For the first scenario, recursive calls will ultimately return None and the original tree remains unmodified. For nodes with no children, the first condition for deleting a node returns root.right (None). Lastly, for nodes with just one child, the existing child is returned so that any further sub-trees remain intact**.**

**7. Attempts and mistakes:**

At first I struggled to work out how to delete a node (with both left and right children) such that the binary search tree properties would still hold. However, I recognised that I could change the value of such a node to the minimum value in its right sub-tree and then delete the original node (containing this minimum value). Furthermore, unlike with the earlier searchBST problem, I recognised that I needed to set the results from the recursive calls to either root.left or root.right as deleting nodes alters the tree structure.
