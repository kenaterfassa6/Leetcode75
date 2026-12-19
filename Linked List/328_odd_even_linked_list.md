# 328. Odd Even Linked List — Medium — Linked List

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        if not head:
            return None
        if not head.next:
            return head

        odd = head
        even = head.next
        even_start = even

        while odd and odd.next and even and even.next:
            odd.next = odd.next.next
            odd = odd.next
            even.next = even.next.next
            even = even.next

        odd.next = even_start
        return head
```
![Uploading image.png…]()

## 1. Problem in my own words:

Given the head of a linked list, rearrange the linked list so that all the nodes with odd indices are grouped together followed by the nodes with even indices. Finally, return the reordered list.

## 2. Key idea / pattern:

I used 3 pointers odd, even and even_start. I used the even_start to connect the even and odd indices at the end. I iterated through the linked list and grouped the odd and even indices separately. Finally, I connected them by setting the odd’s next to even_start.

## 3. Step-by-step approach:

a. Set a condition where the program returns None if the linked list is empty.

b. Set a condition where the program returns head if the linked list has only one element.

c. Set odd to head, even to head.next and even_start to even.

d. Create a while loop where the conditions are odd isn’t None, even isn’t None, odd.next isn’t None and even.next isn’t None.

e. Set odd.next to odd.next.next.

f. Update odd with odd.next since our odd.next has shifted to an odd position.

g. Set even.next to even.next.next.

h. Update even with even.next since our even.next has shifted to an even position.

i. After exiting the loop set odd.next to even_start to connect the even and odd nodes.

j. Return head.

## 4. Walkthrough:

Consider the linked list: 1 → 2 → 3 → 4 → 5.

Initially, odd points to node 1, while even and even_start point to node 2.

- After the first iteration, node 1 is connected to node 3, and node 2 is connected to node 4. The odd pointer moves to node 3, and the even pointer moves to node 4.

- After the second iteration, node 3 is connected to node 5, and node 4 is connected to None. The odd pointer moves to node 5, and the even pointer becomes None.

- The loop stops because even is None.

- Finally, odd.next = even_start connects node 5 directly to node 2.

The resulting linked list is: 1 → 3 → 5 → 2 → 4.

## 5. Complexity:

The time complexity is O(n) since we iterated through the linked list once updating both the even and odd nodes. The space complexity is O(1) since we just used 3 pointers odd, even and even_start to store data and not lists or dictionaries.

## 6. Edge cases:

When given an empty list, the program returns None. When given a linked list of one element, the program recognizes that there are no even-numbered nodes and so returns the head.

## 7. Attempts and mistakes:

At first I attempted to shift both odd and even pointers by setting odd = odd.next.next and even = even.next.next. However, I recognized that simply shifting these pointers did not alter the links between the nodes. To overcome this problem I re-linked the nodes by setting odd.next = odd.next.next and even.next = even.next.next and then shifted the pointers.
