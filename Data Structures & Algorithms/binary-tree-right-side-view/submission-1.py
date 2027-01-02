# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        q = deque()
        if root:
            q.append(root)
        ans = []

        while len(q):
            front = q[0]
            ans.append(front.val)
            tmp = deque()
            while len(q):
                front = q.popleft()
                if front.right:
                    tmp.append(front.right)
                if front.left:
                    tmp.append(front.left)

            q = tmp


        return ans

