# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        count = 0
        cur = head
        while cur:
            cur = cur.next
            count += 1
        delete_indx = count - n
        cur = head
        if delete_indx == 0:
            return head.next
        for i in range(delete_indx - 1):
            cur = cur.next
        cur.next = cur.next.next
        return head

