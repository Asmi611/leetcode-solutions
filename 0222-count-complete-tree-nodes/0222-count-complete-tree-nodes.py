# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countNodes(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        left = root
        right = root
        lh = 0
        rh = 0
        # Calculate leftmost height
        while left:
            lh += 1
            left = left.left
        # Calculate rightmost height
        while right:
            rh += 1
            right = right.right
        # If both heights are equal, tree is perfect
        if lh == rh:
            return (2 ** lh) - 1
        # Otherwise, recursively count both subtrees
        return 1 + self.countNodes(root.left) + self.countNodes(root.right)