# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        result,current=[],[]
        def backtracking(node,targetsum):
            if not node:
                return
            current.append(node.val)
            targetsum-=node.val
            if not node.left and not node.right and targetsum==0:
                result.append(current[:])
            backtracking(node.left,targetsum)
            backtracking(node.right,targetsum)
            current.pop()
        backtracking(root,targetSum)
        return result
