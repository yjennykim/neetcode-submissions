class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        # if not head or left == right:
        #     return head

        dummy = ListNode(-1, head)
        before_left = dummy
        node = head

        for i in range(1, right + 1):
            if i == left - 1:
                before_left = node
            if i == left:
                left_node = node
            if i == right:
                right_node = node
            node = node.next

        after = right_node.next
        prev = before_left
        curr = left_node

        while curr is not after:
            curr.next, prev, curr = prev, curr, curr.next

        before_left.next = prev
        left_node.next = after
        return dummy.next