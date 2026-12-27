# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        current = head
        prev = None
        if head is not None:
            while current.next:
                current_next = current.next
                current.next = prev
                prev = current
                current = current_next
            if current.next == None:
                current.next = prev
            return current
        return head