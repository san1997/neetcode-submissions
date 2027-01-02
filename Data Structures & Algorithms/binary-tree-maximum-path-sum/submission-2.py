# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def dfs(self, root, ans):
        if not root:
            return 0

        left = self.dfs(root.left, ans)
        right = self.dfs(root.right, ans)

        c = root.val
        if left > 0: c += left
        if right > 0: c += right

        # print(root.val, c)
        if (c > ans['ans']):
            ans['ans'] = c

        return root.val + max(max(left, right), 0)

    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        ans = {'ans': -1000000004}

        self.dfs(root, ans)

        return ans['ans']