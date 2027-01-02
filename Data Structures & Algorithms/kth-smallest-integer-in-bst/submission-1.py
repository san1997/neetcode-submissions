# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def dfs(self, root, ans, k, ind):
        if not root:
            return 0
        
        lsize = self.dfs(root.left, ans, k, ind)
        rank = ind + lsize + 1

        # print(root.val, rank)
        if (rank == k):
            ans['ans'] = root.val
        
        rsize = self.dfs(root.right, ans, k, rank)

        return lsize + rsize + 1

    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        ans = {'ans': -1}

        self.dfs(root, ans, k, 0)

        return ans['ans']