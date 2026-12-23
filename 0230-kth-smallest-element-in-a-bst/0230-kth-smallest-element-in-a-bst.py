# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        r = []

        def inorder(node):
            if node is None:
                return

            inorder(node.left)
            r.append(node.val)
            inorder(node.right)

        inorder(root)
        return r[k-1]