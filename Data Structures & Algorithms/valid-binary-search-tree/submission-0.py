# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        q = collections.deque()
        q.append((root, float('-inf'), float('inf')))
        while q:
            item = q.popleft()
            if item[0] is None:
                continue
            if not item[1] < item[0].val < item[2]:
                return False
            q.append((item[0].left, item[1], item[0].val))
            q.append((item[0].right, item[0].val, item[2]))
        return True