# 872. Leaf-Similar Trees — Easy — Binary Tree / DFS

```python
class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        lst1 = []
        lst2 = []

        def check(rootcheck, lst):
            if rootcheck is None:
                return

            if rootcheck.left is None and rootcheck.right is None:
                lst.append(rootcheck.val)
                return

            check(rootcheck.left, lst)
            check(rootcheck.right, lst)

        check(root1, lst1)
        check(root2, lst2)

        return lst1 == lst2
```

![Uploading image.png…]()


**1. Problem in my own words:**

Given two trees, return whether the two trees have similar leaf node sequences.

**2. Key idea / pattern:**

I used an internal function check that appends the value of the leaf to a list. This function goes from left to right storing leaf values in the list. I used this function to see whether the arguments of root1 and root2 bring the same outcome.

**3. Step-by-step approach:**

a. Set two empty list variables lst1 and lst2.

b. Create a check function that has rootcheck(the root to be checked) and lst as arguments.

c. Inside the root check function check whether the root is None. If it is, return None.

d. If a node doesn’t have a left and a right node it becomes a leaf. Thus, append the leaf inside the lst and return None.

e. Call the function with the order of the left root first and then the right root.

f. Exit the function and call the check function on root1 and root2.

g. Compare lst1 and lst2 that results from the check function.

**4. Walkthrough:**

Given two binary trees:

Tree 1:

```text
       3
      / \
     5   1
    / \   \
   6   2   9
```

Tree 2:

```text
       1
      / \
     6   9
        / \
       2   9
```

The check() function goes through the left and right subtrees recursively. Whenever it finds a leaf node, it appends its value to the list. For the first tree, lst1 becomes [6, 2, 9]. For the second tree, lst2 becomes [6, 2, 9]. When we compare the two lists using lst1 == lst2, they are equal. Therefore, the program returns True.

**5. Complexity:**

The time complexity is O(n+m) while n and m are the number of nodes of the two trees. This is because our program traverses the tree only once. The space complexity also becomes O(n+m) where n and m represent the two trees. This is because our program uses 2 lists to track the leaf nodes.

**6. Edge cases:**

If rootcheck is None, the function returns without adding anything to the list. If the rootcheck is a single node tree, the root is also a leaf, so its value is appended to the list.

**7. Attempts and mistakes:**

I tried to use root instead of root1 and root2. I also tried to return nested lists instead of collecting the leaf values in separate lists. I fixed these mistakes by adding a base case and using two separate lists to store and compare the leaf values.
