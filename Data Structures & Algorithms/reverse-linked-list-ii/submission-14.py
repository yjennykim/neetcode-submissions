# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        # base case, reverse one element or no elements
        if not head or left == right: return head
        dummy = ListNode(0, head)

        before_left = left_node= right_node= after_right = None
        node = dummy
        i = 0
        while node:
            if i == left - 1: before_left = node 
            if i == left: left_node = node
            if i == right: right_node = node
            if i == right + 1: after_right = node
            node = node.next
            i += 1
        
        before_left.next = None
        right_node.next = None

        prev = None 
        curr = left_node
        while curr:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp
            

        before_left.next = right_node
        left_node.next = after_right

        return dummy.next 


