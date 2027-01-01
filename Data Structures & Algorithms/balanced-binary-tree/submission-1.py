# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBal(self, root):
        hl, bl = 0, True
        hr, br = 0, True

        if not root:
            return 0, True

        if root.left:
            hl, bl = self.isBal(root.left)
        if root.right:
            hr, br = self.isBal(root.right)

        return max(hl, hr) + 1, bl and br and (abs(hr - hl) <= 1)

    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        h, b = self.isBal(root)

        return b