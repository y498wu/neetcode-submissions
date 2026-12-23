# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p == None and q == None:
            return True
        elif p == None or q == None:
            return False
        elif p.left==None and p.right==None and q.left==None and q.right==None:
            return p.val == q.val
        elif p.left==None and q.left==None:
            return p.val == q.val and self.isSameTree(p.right, q.right)
        elif p.right==None and q.right==None:
            return p.val == q.val and self.isSameTree(p.left, q.left)
        else:
            return p.val == q.val and self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
        