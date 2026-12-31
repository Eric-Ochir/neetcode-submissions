# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head or not head.next:
            return 
        nodes = []
        curr = head
        while curr: 
            nodes.append(curr)
            curr = curr.next
        
        m = len(nodes) - n
        if m == 0:
            return head.next
            
        nodes[m - 1].next = nodes[m].next
        return nodes[0]