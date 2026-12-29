# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return None
        fast, slow = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        cur1 = slow.next
        slow.next = None
        prev = None
        while cur1:
            temp = cur1.next
            cur1.next = prev
            prev = cur1
            cur1 = temp
        first, second = head, prev
        cur = first
        first = first.next
        while first and second:
            cur.next = second
            second = second.next
            cur = cur.next
            cur.next = first
            first = first.next
            cur = cur.next

            

            
            

