# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def getLast(self, node):
        while node and node.next and node.next.next:
            node = node.next

        if not node:
            return node
        
        last = node.next
        node.next = None
        return last

    def reorderList(self, head: Optional[ListNode]) -> None:
        curr = head

        while curr and curr.next:
            last = self.getLast(curr)
            if last:
                last.next = curr.next
                curr.next = last
            curr = curr.next.next