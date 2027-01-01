# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def dfs(self, root, p, q, ans):
        if not root:
            return 0

        l = self.dfs(root.left, p, q, ans)
        r = self.dfs(root.right, p, q, ans)
        c = 1 if root.val == p.val or root.val == q.val else 0

        if l == 2 or r == 2:
            return l+r+c

        if l + r + c == 2:
            ans['ans'] = root

        return l+r+c

    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        ans = {'ans': None}

        self.dfs(root, p, q, ans)

        return ans['ans']

        