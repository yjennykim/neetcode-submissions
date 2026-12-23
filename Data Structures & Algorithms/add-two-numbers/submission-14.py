# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0
        dummy = ListNode(-1)
        curr = dummy

        while l1 and l2:
            s = l1.val + l2.val + carry
            node = ListNode(s % 10)
            curr.next = node
            carry = (s // 10)
            
            l1 = l1.next
            l2 = l2.next
            curr = curr.next

        while l1:
            s = l1.val + carry
            node = ListNode(s % 10)
            carry = s // 10
            curr.next = node
            curr = curr.next
            l1 = l1.next   

        while l2:
            s = l2.val + carry
            node = ListNode(s % 10)
            carry = s // 10
            curr.next = node
            curr = curr.next
            l2 = l2.next

        if carry:
            curr.next = ListNode(carry % 10)

        return dummy.next