# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        q = []
        map = {}
        for i in range(len(lists)):
            l = lists[i]
            map[i] = l
            if l:
                heapq.heappush(q, (l.val, i))

        final = ListNode(0)
        ans = final
        # print(q)
        while len(q):
            front = q[0]
            heapq.heappop(q)

            ans.next = map[front[1]]
            map[front[1]] = map[front[1]].next
            ans = ans.next
            if map[front[1]]:
                heapq.heappush(q, (map[front[1]].val, front[1]))

        return final.next