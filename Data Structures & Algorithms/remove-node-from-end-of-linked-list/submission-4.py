# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        second, first = dummy, dummy
        for _ in range(n + 1):
            second = second.next

        # be n apart
        while second:
            first = first.next
            second = second.next
        

        first.next = first.next.next
        return dummy.next