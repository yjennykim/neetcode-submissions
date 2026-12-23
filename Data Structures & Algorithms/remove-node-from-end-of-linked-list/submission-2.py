# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        total = 0
        curr = head
        while curr:
            total += 1
            curr = curr.next
        
        steps = total - n
        if steps == 0:
            return head.next
        
        curr = head
        for _ in range(steps - 1): # steps - 1 to stop before
            curr = curr.next
        
        curr.next = curr.next.next
        return head
