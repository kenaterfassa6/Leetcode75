# 206. Reverse Linked List — Easy — Linked List

```python
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev = None
        current = head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        return prev
```

<img width="1889" height="914" alt="image" src="https://github.com/user-attachments/assets/ce0a9e0c-17f7-48a6-adf5-9442b75ec0a0" />

**1. Problem in my own words:**

Given a linked list return the reversed version.

**2. Key idea / pattern:**

I used 3 pointers(prev,next_node and current) for my solution. The previous represents the leading node where we should point to so that the link is reversed. The current represents the current node that we need to update to reverse the link. The next_node variable stores the next of current so that we don’t lose it in the process of assigning current.next to prev.

**3. Step-by-step approach:**

a. Assign a prev variable to None.

b. Assign a current variable to head.

c. Iterate through the linked list with the condition that current isn’t None.

d. Set a variable next_node to current.next to store the current’s next variable so that it doesn’t get lost in the process of assigning current.next to prev.

e. Set current.next to prev to reverse the list because this makes it point to the previous node.

f. Update prev’s value by making it equal to current.

g. Update current’s value by setting it equal to next_node.

h. Return prev.

**4. Walkthrough:**

Let's take the linked list 1 → 2 → 3 → None.

Initially, prev = None and current = head (node 1).

- Iteration 1: Store node 2 in next_node. Reverse node 1's pointer to None. Move prev to node 1 and current to node 2.
- Iteration 2: Store node 3 in next_node. Reverse node 2's pointer to node 1. Move prev to node 2 and current to node 3.
- Iteration 3: Store None in next_node. Reverse node 3's pointer to node 2. Move prev to node 3 and current to None.

The loop stops, and we return prev, which is now the new head.

Final result: 3 → 2 → 1 → None

**5. Complexity:**

The time complexity is O(n) since we only visit the nodes only once. The space complexity is O(1) because we didn’t use extra data structures to store states, we just used 3 pointer variables.

**6. Edge cases:**

If there are no nodes in a list (i.e. head is None) then the code simply returns None. In the case of one node, the next of this one node is set to None and the original node is returned.

**7. Attempts and mistakes:**

Originally I attempted to link prev.next to current. However, ‘prev’ was None and so this produced an error. Furthermore, I also used a while loop based on both ‘current’ and ‘current.next’ bypassing the final node. Finally, I returned ‘current’ rather than ‘prev’. To fix these issues I modified my code to use a while loop based on just ‘current’, stored the next node and then reversed the link. Finally, I returned ‘prev’ as the head of the list.
