# 2095. Delete the Middle Node of a Linked List — Medium — Linked List / Fast & Slow Pointers

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:

        if not head or not head.next:
            return None

        slow = head
        fast = head
        prev = None

        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next

        prev.next = slow.next

        return head
```

<img width="1873" height="908" alt="image" src="https://github.com/user-attachments/assets/45b19ee6-31c2-4d28-8e53-88a3a0846f3a" />

## 1. Problem in my own words:

Given the head of a linked list, return the head of the updated list after deleting the middle node.

## 2. Key idea / pattern:

I used fast and slow pointers technique to solve this problem because it helped me reach the middle node faster. I initially set a prev variable to track the previous node. We initialize both the fast and the slow pointers from the head and make the slow pointer move 1 step forward and the fast pointer move 2 steps ahead. By the time the fast pointer reaches the end ( it can be None in the case of odd number of elements), our slow pointer is at the middle node. We then set the next of our previous node to the next of our slow pointer node.

## 3. Step-by-step approach:

a. Set a condition where the program returns None if the linked list has 1 or no elements at all.

b. Set the variables slow and fast to head.

c. Set the variable prev to None.

d. Create a while loop that iterates as long as fast and fast.next aren’t None.

e. Update prev to slow.

f. Update slow to slow.next.

g. Update fast to fast.next.next

h. After exiting the loop set prev.next to slow.next.

i. Return None.

## 4. Walkthrough:

Consider the linked list: 1 → 2 → 3 → 4 → 5.

Initially, slow and fast both point to the first node, and prev is initialized to None.

- After the first iteration, prev points to 1, slow points to 2, and fast points to 3.

- After the second iteration, prev points to 2, slow points to 3, and fast points to 5.

- The loop stops because fast.next is None. At this point, slow points to the middle node (3), and prev points to the node before it (2).

- Finally, prev.next = slow.next connects node 2 directly to node 4, removing node 3.

The resulting linked list is: 1 → 2 → 4 → 5.

## 5. Complexity:

The time complexity is O(n) since we iterated through the while loop approximately n/2 times. The space complexity is O(1) because we didn’t use additional data structures like lists or dictionaries,but 3 variables.

## 6. Edge cases:

In the case of an empty linked list, checking if ‘not head’ or ‘not head.next’ turns out to be true as ‘head’ is None and so the method returns None (without accessing any nodes). In the case of a single node, ‘not head.next’ is true as there is just one node and it does not have a ‘next’ node. So, the method also returns None.

## 7. Attempts and mistakes:

At first I tried to determine the length of a linked list and then re-traverse it to find the middle node. Further, my loop was incorrectly written so that ‘prev’ referred to the middle node rather than the node prior to the middle.
