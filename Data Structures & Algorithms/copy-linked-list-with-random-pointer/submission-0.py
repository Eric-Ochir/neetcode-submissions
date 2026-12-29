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
        copy_nodes = {None: None}
        curr = head
        while curr:
            copy = Node(curr.val)
            copy_nodes[curr] = copy
            curr = curr.next

        curr = head
        while curr:
            copy = copy_nodes[curr]
            copy.next = copy_nodes[curr.next]
            copy.random = copy_nodes[curr.random]
            curr = curr.next
        return copy_nodes[head]