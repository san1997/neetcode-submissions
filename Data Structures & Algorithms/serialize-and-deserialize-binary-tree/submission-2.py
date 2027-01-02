# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root:
            return ""
        q = deque()
        q.append(root)

        arr = []

        while len(q):
            tmp = deque()

            while len(q):
                front = q.popleft()
                if front:
                    tmp.append(front.left)
                    tmp.append(front.right)
                    arr.append(str(front.val))
                else:
                    arr.append('None')
            
            q = tmp
        
        return ",".join(arr)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:

        if data == "":
            return None
        arr = [(int(x) if x != 'None' else None) for x in data.split(",")]
        # print(arr)

        root = TreeNode(arr[0])

        q = deque()
        q.append(root)

        ind = 1

        while ind < len(arr) and len(q):
            # print(ind, arr[ind], q)
            front = q.popleft()
            front.left = TreeNode(arr[ind]) if arr[ind] is not None else None
            front.right = TreeNode(arr[ind+1]) if arr[ind+1] is not None else None

            if front.left:
                q.append(front.left)
            if front.right:
                q.append(front.right)

            ind += 2


        return root
