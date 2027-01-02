# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def dfs(self, root):
        lmin, lmax, rmin, rmax = root.val, root.val, root.val, root.val
        lvalid, rvalid = True, True

        if root.left:
            lmin, lmax, lvalid = self.dfs(root.left)
            lvalid = lvalid and root.val > lmax
        if root.right:
            rmin, rmax, rvalid = self.dfs(root.right)
            rvalid = rvalid and root.val < rmin

        # print(root.val, lmin, lmax, rmin, rmax)
        return lmin, rmax, lvalid and rvalid


    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        a, b, ans = self.dfs(root)

        return ans