"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        old_to_new = {None: None}
        dummy = Node(0)

        start = dummy 
        curr = head
        while curr:
            start.next = Node(curr.val)
            old_to_new[curr] = start.next
            curr = curr.next
            start = start.next
        while head:
            old_to_new[head].random = old_to_new[head.random]
            head = head.next

        return dummy.next