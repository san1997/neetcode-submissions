"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        copy = Node(0)
        copycurr = copy
        curr, ind = head, 0
        omap = {}
        nmap = {}
        while curr:
            copycurr.next = Node(curr.val)
            copycurr = copycurr.next
            nmap[ind] = copycurr

            omap[curr] = ind
            curr = curr.next
            ind += 1
        
        curr = head
        copycurr = copy.next
        while curr:
            if curr.random:
                index = omap[curr.random]
                copycurr.random = nmap[index]

            curr = curr.next
            copycurr = copycurr.next

        return copy.next

