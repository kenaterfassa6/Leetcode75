**700. Search in a Binary Search Tree — Easy — Binary Search Tree / Recursion**

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        if not root:
            return None
        if val==root.val:
            return root

        if val<root.val:
            return self.searchBST(root.left,val)
        if val>root.val:
            return self.searchBST(root.right,val)
```

<img width="1892" height="906" alt="image" src="https://github.com/user-attachments/assets/4516466c-21a3-44c6-a66c-8a78b0fc7287" />


**1. Problem in my own words:**

Given a binary search tree and a value (val) we are to find a node containing that value and return the corresponding sub-tree. If there is no such node we return None.

**2. Key idea/pattern:**

Using recursion in a binary search tree all nodes in the left sub-tree of a given node will contain values less than that of the given node and all nodes in the right sub-tree will contain values greater than that of the given node. As a result I was able to investigate only one sub-tree at a time and not all nodes in the tree.

**3. Step-by-step approach:**

a.      Determine whether the root is None and return None in this case. 

b.      If the value to be found (val) is the same as that held in the root node then return the root. 

c.      Should val be less than the value held in the root node then make a recursive call to searchBST, providing the left sub-tree (root.left) and val as inputs. 

d.      Should val be greater than the value held in the root node then make a recursive call to searchBST providing the right sub-tree (root.right) and val as inputs. Recursion continues in this manner until either the required node is identified or the root is None (and so None is returned).

**4. Walkthrough:**

For example, with root = [4,2,7,1,3], and val = 2 – the initial root node has value 4. As 2 is less than 4 we make a recursive call to searchBST providing the left sub-node of the initial root node (node 4) as the new root. On the next occasion that searchBST is called the root node has value 2 and as val is equal to this value, the root node is returned. As mentioned previously, the root node also points to both of its sub-nodes (nodes 1 and 3) and so the whole sub-tree [2,1,3] is returned.

**5. Complexity**

The Time Complexity of this solution is O(h) – where h represents the height of the tree. For a balanced tree this reduces to O(log n) but for an unbalanced tree may increase to O(n) in the worst case. The space complexity is also O(h) due to the extra space used to store the information regarding each recursive call – which may increase to O(n) in the worst case.

**6. Edge cases:**

As mentioned above, three key situations require special consideration – firstly where the tree is empty (in which case None is returned by the first if statement); secondly where the required value cannot be found (and so eventually a None root is encountered and None is returned); and thirdly where the required value matches that of the original root node (and so the whole tree is returned – with no further recursive calls being made).

**7. Attempts and Mistakes:**

To begin with I struggled to recognise that returning the root node would cause the whole sub-tree to be returned – rather than just the root. However, I recognised that the root node is an object of type TreeNode and so contains both the value of the node and links to both of its sub-nodes. Thus, by returning the root node we automatically also have access to all of the nodes linked to it – and do not need to return any of the sub-nodes explicitly.
