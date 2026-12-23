# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # # FIX: Base case
        # if not head or not head.next:
        #     return

        root = head
        slow, fast = head, head.next
        
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # slow = midpoint
        # Reverse
        prev = None
        slow.next, curr = None, slow.next
        while curr:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp
        
        mid = prev

        # Reorder
        p1, p2 = root, mid
        while p2: # FIX: loop condition
            tmp1, tmp2 = p1.next, p2.next
            p1.next = p2
            p2.next = tmp1

            p1, p2 = tmp1, tmp2
        if p1:
            p1.next = None
        
