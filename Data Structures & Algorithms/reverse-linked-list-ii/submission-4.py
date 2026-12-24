class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        if not head or left == right:
            return head

        dummy = ListNode(0, head)  # ADDED: virtual node before head
        curr = dummy               # CHANGED: start at dummy so count == left - 1 is always found
        prev_of_left, next_of_right = None, None
        left_node = right_node = None
        count = 0                  # CHANGED: 0-based for dummy

        while curr:
            if count == left - 1:
                prev_of_left = curr
            elif count == left:
                left_node = curr
            elif count == right:
                right_node = curr
            elif count == right + 1:
                next_of_right = curr
            curr = curr.next
            count += 1

        prev_of_left.next = None   # CHANGED: no `if prev_of_left:` guard needed
        if right_node:
            right_node.next = None

        prev, curr = None, left_node
        while curr:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp

        left_node.next = next_of_right
        prev_of_left.next = prev     # CHANGED: always reattach to `prev` (new slice head)

        return dummy.next          # CHANGED: always return `dummy.next`