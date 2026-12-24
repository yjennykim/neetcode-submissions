class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        # CHANGED: Guard against empty list or no-op reversal (prevents AttributeError on head.val)
        if not head or left == right:
            return head

        curr = head
        prev_of_left, next_of_right = None, None
        # CHANGED: Initialize boundary pointers to avoid UnboundLocalError if bounds are ever off
        left_node, right_node = None, None
        count = 1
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

        # Cut off left portion
        if prev_of_left:
            prev_of_left.next = None

        # Cut off right portion
        # CHANGED: Guard right_node before dereferencing .next
        if right_node:
            right_node.next = None

        # Reverse middle
        prev, curr = None, left_node
        while curr:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp

        left_node.next = next_of_right
        if prev_of_left:
            # CHANGED: Reattach `prev` (new head of reversed slice) instead of `right_node` (now the tail)
            prev_of_left.next = prev
            # CHANGED: Return `head` directly when left > 1 (avoids wrong `head.val == right` check)
            return head

        # CHANGED: Return `prev` when reversal started at the original head (left == 1)
        return prev