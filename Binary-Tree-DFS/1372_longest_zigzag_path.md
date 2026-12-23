# 1372. Longest ZigZag Path in a Binary Tree — Medium — Binary Tree / DFS

```python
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
```
<img width="1890" height="923" alt="image" src="https://github.com/user-attachments/assets/730836c0-33f9-432c-9fd4-e9a034b88217" />

**1. Problem in my own words:** Given a binary tree, return the longest ZigZag path where we go from left to right or right to left consistently.

**2. Key idea / pattern:** I used the idea of both DFS and recursion to traverse the tree. I kept two variables right and left to track the path length as I go through the tree. When I go left, the left value gets updated to right +1 and when I go right the right value gets updated to left+1 because the ZigZag path must change every time.

**3. Step-by-step approach:**

a. Set up a global variable longest.

b. Create a helper function dfs with the arguments node, left and right.

c. Access the global variable longest by declaring nonlocal.

d. If the node is None, return None.

e. Update the longest variable to the maximum of the longest, left and right.

f. Call the dfs function on the left root and update the left argument with right +1.

g. Call the dfs function on the right root and update the right argument with left+1.

h. Call the dfs function on the arguments root,0 and 0.

i. Return longest.

**4. Walkthrough:**

Let's take the following binary tree:

```text
        1
       / \
      2   3
     / \
    4   5
```

Start at node 1 with left = 0 and right = 0.

Move left to node 2. left = 0 + 1 = 1, right = 0.

Move left to node 4. left = 0 + 1 = 1, right = 0. We cannot continue the previous ZigZag because we moved left twice.

Node 4 has no children, so DFS returns to node 2.

From node 2, we move right to node 5.

left = 0, right = 1 + 1 = 2.

The longest ZigZag path is 1 → 2 → 5.

Output: 2

**5. Complexity:** The time complexity is O(n) since every node is visited only once. The space complexity is O(h) because the recursion stack depends on the height of the tree.

**6. Edge cases:** If the tree keeps moving in the same direction, the counter resets instead of continuing the previous ZigZag path. If the tree is empty, our program returns 0.

**7. Attempts and mistakes:** Initially I was confused on how I could keep the left and right counters updated each time I went through a ZigZag path. So I referred to some Youtube videos to realize that I can update the left counter by incrementing the right by 1 and vice versa.
```
