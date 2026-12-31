# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:

    def remove(self, node, n):
        if not node:
            return 0, node
        
        pos, nex = self.remove(node.next, n)
        pos += 1
        node.next = nex

        if (pos == n):
            return pos, node.next
        return pos, node
        
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode()
        dummy.next = head

        self.remove(dummy, n)

        return dummy.next