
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
