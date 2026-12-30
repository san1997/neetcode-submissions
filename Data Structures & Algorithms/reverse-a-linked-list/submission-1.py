# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverse(self, head):
        if head is None or head.next is None:
            return head, head
        
        h, t = self.reverse(head.next)
        t.next = head

        return h, head

    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        h, t = self.reverse(head)

        if t:
            t.next = None

        return h