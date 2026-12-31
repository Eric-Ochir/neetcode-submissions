# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy

        carry = 0
        while l1 and l2:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0
            val = val1 + val2 + carry

            carry = val // 10
            val = val % 10

            curr.next = ListNode(val)

            curr = curr.next
            l1 = l1.next
            l2 = l2.next

        while not l1 and l2:
            val = l2.val + carry
            carry = val // 10
            val = val % 10
            curr.next = ListNode(val)
            curr = curr.next
            l2 = l2.next

        while not l2 and l1:
            val = l1.val + carry
            carry = val // 10
            val = val % 10
            curr.next = ListNode(val)
            curr = curr.next
            l1 = l1.next

        if carry > 0:
            curr.next = ListNode(carry)

        return dummy.next