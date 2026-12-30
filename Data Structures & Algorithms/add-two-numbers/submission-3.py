# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        cur = dummy
        carry = 0
        while l1 and l2:
            number = l1.val + l2.val + carry
            carry = number // 10
            number = number % 10
            cur.next = ListNode(number)
            l1, l2 = l1.next, l2.next
            cur = cur.next
        while l1:
            number = l1.val + carry
            carry = number // 10
            number = number % 10
            cur.next = ListNode(number)
            l1 = l1.next
            cur = cur.next
        while l2:
            number = l2.val + carry
            carry = number // 10
            number = number % 10
            cur.next = ListNode(number)
            l2 = l2.next
            cur = cur.next
        if carry:
            cur.next = ListNode(carry)
        return dummy.next
