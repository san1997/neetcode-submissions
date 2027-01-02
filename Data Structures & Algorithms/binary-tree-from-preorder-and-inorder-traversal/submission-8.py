# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        map = {}
        for ind in range(len(inorder)):
            map[inorder[ind]] = ind

        return self.build(preorder, inorder, 0, len(preorder)-1, 0, len(inorder)-1, map)

    def build(self, preorder, inorder, pl, pr, inl, inr, map):
        if pl > pr or inl > inr:
            return None
        # print(preorder, inorder)

        if pl == pr:
            return TreeNode(preorder[pl])
        
        # print(pl, pr, inl, inr)
        val = preorder[pl]
        ind = -1

        # for i in range(inl, inr+1):
        #     x = inorder[i]
        #     if x == val:
        #         ind = i
        ind = map[val]
        szl = ind - inl
        szr = inr - ind

        left, right = None, None
        if szl:
            left = self.build(preorder, inorder, pl+1, pl+szl, inl, ind-1, map)
        if szr:
            right = self.build(preorder, inorder, pl+szl+1, pr, ind+1, inr, map)

        return TreeNode(val, left, right)
        