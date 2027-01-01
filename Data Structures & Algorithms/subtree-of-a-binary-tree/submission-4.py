# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   

    def isSame(self, a, b):
        if not a and not b:
            return True
        
        if not a or not b:
            return False

        return (a.val == b.val) and self.isSame(a.left, b.left) and self.isSame(a.right, b.right)

    def isSubtree(self, root: Optional[TreeNode], subroot: Optional[TreeNode]) -> bool:

        if not root:
            if not subroot: return True
            return False

        same = self.isSame(root, subroot)
        # print(root.val)
        # if same:
        #     print(root.val, subroot.val)
        return same or self.isSubtree(root.left, subroot) or self.isSubtree(root.right, subroot)
        