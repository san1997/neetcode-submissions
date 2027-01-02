# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        ans = []
        if not root: return ans

        q = deque()
        q.append(root)
        while len(q):
            tmp = deque()
            ls = []

            while len(q):
                front = q.popleft()
                ls.append(front.val)

                if front.left:
                    tmp.append(front.left)
                if front.right:
                    tmp.append(front.right)

            q = tmp
            ans.append(ls)
    
        return ans


