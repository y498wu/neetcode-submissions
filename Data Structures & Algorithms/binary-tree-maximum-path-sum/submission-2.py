# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = float('-inf')

        def gain(node):
            nonlocal res
            if not node:
                return 0
            leftTree = max(0, gain(node.left))
            rightTree = max(0, gain(node.right))
            res = max(res, node.val + leftTree + rightTree)
            return node.val + max(leftTree, rightTree)
        
        gain(root)
        return res




