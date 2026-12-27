**1161. Maximum Level Sum of a Binary Tree — Medium — Binary Tree / BFS**

```python
class Solution:
    def maxLevelSum(self, root: Optional[TreeNode]) -> int:
        level = [root]
        maxsum = root.val
        result = 1
        count = 1
        while level:
            lst = []
            totalsum = 0
            for i in level:
                totalsum += i.val
                if i.left:
                    lst.append(i.left)
                if i.right:
                    lst.append(i.right)
            if totalsum > maxsum:
                maxsum = totalsum
                result = count
            level = lst
            count += 1
        return result
```

<img width="1902" height="917" alt="image" src="https://github.com/user-attachments/assets/1ac06bc4-d466-4602-83ab-9f147b364ae1" />


**1. Problem in my own words:**

Given a binary tree, find which level has the largest sum of its nodes. Should multiple levels have the same largest sum then return the earliest such level.

**2. Key idea / pattern**:

I traversed the tree using a breadth first search and for each level worked out the sum of node values. Comparing this with a variable storing the largest sum so far (maxsum) allowed me to determine whether to update both maxsum and result. A further variable (count) was used to identify which level was being analysed.

**3. Step-by-step approach**

a.      Construct a list containing just the root node.

b.      Assign maxsum to be equal to the root node’s value.

c.      Assign both result and count to 1 – as the root node is on level 1.

d.      While ‘level’ is not empty do:

e.      Construct an empty list (lst) to hold nodes for the next level. Set totalsum to 0.

f.       For each node in ‘level’, add the node’s value to totalsum.

g.      Add the left and right child nodes (where they exist) to lst.

h.      If totalsum > maxsum then set both maxsum and result to these values.

i.       Assign level to be equal to lst and increase count by 1.

**j.**       Return result.

**4. Walkthrough**

For root = [1,7,0,7,-8], initially level contains just the root node (value 1) and maxsum is set to 1. As totalsum is not larger than maxsum, result is not updated. Instead, the children nodes (7 and 0) are added to lst and count is increased to 2. Next, level comprises [7,0] and totalsum is 7. As this is larger than maxsum, both variables are updated – maxsum becomes 7 and result becomes 2. Then, level comprises [7,-8] and totalsum is -1. Again, as this is not larger than maxsum, result is not updated. As there are no children for either node, lst is empty and the while loop stops. Finally, 2 is returned by the program.

**5. Complexity**

As each node in the tree is analysed just once, the time complexity of my solution is O(n). In the worst case scenario, extra lists are created to store nodes for both the current and next levels and so the space complexity is also O(n).

**6. Edge Cases**

There are three key edge cases to consider – where there is just one node in the tree, where all nodes have negative values and where two or more levels have the same maximum sum. Should there be just one node in the tree then level 1 is returned as there are no further levels. Even when all nodes have negative values my code still works as I initialised maxsum to be the root node’s value (and not 0). Lastly, should two or more levels share the largest sum then again my code functions correctly – returning the earliest such level as I only update result when totalsum is larger (and not equal to) maxsum.

**7. Attempts and mistakes**

As I already knew how to perform a level order traversal of a tree (from a previous problem), I used an analogous method. To cater for negative values I initialised maxsum to be the root node’s value. Further, to ensure that the earliest level is returned when two or more levels share the maximum sum, I used the ‘greater than’ (>) symbol rather than ‘greater than or equal to’ (>=).
