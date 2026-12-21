# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        dummy = ListNode()
        start = dummy
        nodes = set()
        while head:
            start.next = head
            if start.next.next not in nodes:
                nodes.add(start.next)
            else:
                return True
            head = head.next
        return False
