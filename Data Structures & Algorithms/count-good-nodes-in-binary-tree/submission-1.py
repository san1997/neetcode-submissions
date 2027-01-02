# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def good(self, root, val):
        l, r = 0,0
        c = root.val >= val
        if root.left:
            l = self.good(root.left, max(root.val, val))
        if root.right:
            r = self.good(root.right, max(root.val, val))

        return l+r+1 if c else l+r

    def goodNodes(self, root: TreeNode) -> int:
        return self.good(root, -101)