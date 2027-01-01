# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def dfs(self, root, ans):
        left = self.dfs(root.left, ans) if root.left else 0
        right = self.dfs(root.right, ans) if root.right else 0

        ans['ans'] = max(ans['ans'], left + right)

        return max(left, right) + 1

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        ans = {'ans' : -1}

        self.dfs(root, ans)

        return ans['ans'];