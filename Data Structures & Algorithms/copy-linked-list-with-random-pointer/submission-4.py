
class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        mapping = {} # map old node -> new node

        curr = head
        
        while curr:
            node = Node(curr.val)
            mapping[curr] = node
            curr = curr.next 

        curr = head
        while curr:
            curr2 = mapping[curr]
            nxt2 = mapping.get(curr.next, None)
            random2 = mapping.get(curr.random, None)

            curr2.next = nxt2
            curr2.random = random2
            curr = curr.next

        return mapping.get(head, None)
