**199. Binary Tree Right Side View — Medium — Binary Tree / BFS**

```python
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> list[int]:
        result = []
        if root == None:
            return result
        level = [root]
        while level:
            result.append(level[-1].val)
            lst = []
            for i in level:
                if i.left:
                    lst.append(i.left)
                if i.right:
                    lst.append(i.right)
            level = lst
        return result
```

<img width="1877" height="910" alt="image" src="https://github.com/user-attachments/assets/fc62417b-9af5-40f1-80e6-3bf6a368d7eb" />


**1. Problem in my own words:**

Given a binary tree, return a list containing the values of the nodes which can be viewed from the right hand side of the tree (from top to bottom).

**2. Key idea/Pattern:**

To solve this problem I used a breadth first search approach. For each level of nodes in the tree, I stored them in a list referred to as ‘level’ – from left to right. I then accessed the final element of this list to obtain the right most node of that level. Another list called ‘lst’ was used to hold the child nodes of those in ‘level’ – to pass on to the next level.

**3. Step-by-step approach:** 

a)      Initialize an empty list called ‘result’ to store the right most node values.

b)     If root is None then return ‘result’.

c)      Initialize a list called ‘level’ with the root node in.

d)     Whilst ‘level’ is not empty do the following:

e)     Add the value of the final node in ‘level’ to ‘result’.

f)       Initialize a new empty list called ‘lst’ to store nodes for the next level.

g)      For each node in ‘level’, add their left and right child nodes (if they exist) to ‘lst’.

h)     Update ‘level’ to be equal to ‘lst’ to process nodes at the next level.

i)       Finally return ‘result’.

**4. Walkthrough**

For example, with root = [1,2,3,null,5,null,4], initially ‘level’ contains just the root node (value 1). We add 1 to ‘result’ and save the children of node 1 – nodes 2 and 3 – into ‘lst’. We then update ‘level’ to be ‘lst’. For the next level, ‘level’ contains nodes 2 and 3. Again we add the final node (node 3) to ‘result’ and save the children of both nodes – node 5 and node 4 – into ‘lst’. For the final level we add node 4 to ‘result’. As neither node 5 nor node 4 have any children, ‘lst’ becomes empty. We then update ‘level’ to be ‘lst’ and exit from the while loop – returning [1,3,4] as required.

**5. Complexity**

As mentioned above, we process each node in the tree once and so the time complexity of this solution is O(n). In the worst case scenario we use two lists to store both the nodes for each level and the right most node values – resulting in a space complexity of O(n).

**6. Edge Cases**

There are three main edge cases to consider – an empty tree, a tree with just one node and a tree where all nodes have just left children. For an empty tree, our code checks whether root is None and returns an empty list. For a tree with just one node, we add the value of this node to ‘result’ and then exit as there are no child nodes. For trees where all nodes have just left children, our solution still works as we add the final (left or right) node of each level to ‘result’.

**7. Attempts and mistakes:**

At first I struggled to realise how to process the nodes of a tree level by level. However, I recognised that by storing nodes of each level (from left to right) in a list I could easily retrieve the final element of this list to identify the right most node. Furthermore, I recognised that the right most node of a particular level does not need to be a right child node.
