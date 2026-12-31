# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        final = ListNode(0)
        ans = final
        c = 0
        while l1 and l2:
            v = (l1.val + l2.val + c) %10
            c = (l1.val + l2.val + c) // 10

            ans.next = ListNode(v)
            ans = ans.next
            l1 = l1.next
            l2 = l2.next

        while l1 :
            v = (l1.val + c) %10
            c = (l1.val + c) // 10

            ans.next = ListNode(v)
            ans = ans.next
            l1 = l1.next

        while l2:
            v = (l2.val + c) %10
            c = (l2.val + c) // 10

            ans.next = ListNode(v)
            ans = ans.next
            l2 = l2.next

        if c:
            ans.next = ListNode(c)

        return final.next

        