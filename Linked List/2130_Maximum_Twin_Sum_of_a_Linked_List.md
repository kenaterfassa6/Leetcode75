# 2130. Maximum Twin Sum of a Linked List — Medium — Linked List

## Python Solution

```python
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        prev = None
        current = slow

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        t1 = head
        t2 = prev
        total = 0

        while t2:
            total = max(t1.val + t2.val, total)
            t1 = t1.next
            t2 = t2.next

        return total
```
<img width="1878" height="929" alt="image" src="https://github.com/user-attachments/assets/07cd4fc0-79d7-4959-80fa-a083a418cc8a" />

## 1. Problem in my own words

Given a linked list with a guaranteed even number of nodes, find the maximum sum of twin nodes.

## 2. Key idea / pattern

I first tried to find the middle part of the linked list. I then reversed the 2nd half of the linked list. Finally, I paired the corresponding nodes of the 1st and the 2nd half of the linked list to find their sum. I used a total variable to track the maximum sum. Finally, total is returned.

## 3. Step-by-step approach

a. Use fast and slow pointer technique to find the middle part of the linked list. (Mentioned in leetcode 2085).

b. Reverse the 2nd half of the linked list. (Mentioned in leetcode 206).

c. Set t1 to head.

d. Set t2 to prev (the head of the reversed half).

e. Set total to 0.

f. Create a while loop that runs in the condition where t2 isn’t None.

g. Update the total to the max of the sum of t1 and t2 and total.

h. Update t1 to t1.next and t2 to t2.next.

i. Return total by exiting the loop.

## 4. Walkthrough

Given the linked list: `[5, 4, 2, 1]`

- Use slow and fast pointers to find the beginning of the second half (node 2).
- Reverse the .next references, changing 2 → 1 into 1 → 2.
- prev now points to node 1.
- Set t1 = head (node 5) and t2 = prev (node 1).
- Initialize total = 0.
- First pair: 5 + 1 = 6. Update total to 6.
- Second pair: 4 + 2 = 6. The maximum remains 6.
- t2 becomes None, so the loop ends.
- Return 6, the maximum twin sum.

## 5. Complexity

The time complexity of this program is O(n) time since we traversed the list a maximum of n/2 times which rounds to time of O(n). The space complexity is O(1) because we used variables to store everything including the maximum sum and not other data structures.

## 6. Edge cases

For two nodes the slow pointer moves to point at the second node. The second half is then reversed and the loop runs once to find the one pair sum. If all nodes contain the same value then each pair will give the same pair sum – and this value is retained as the maximum by max().

## 7. Attempts and mistakes

Initially, I set prev = slow and current = slow.next, which made the reversal start after the middle node. I fixed it by setting prev to None and current to slow.
