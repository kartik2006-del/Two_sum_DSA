# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isValidBST(self, root):
        def valid(node,left,right):
            if not node:
                return True
            if node.val>=right or node.val<=left:
                return False
            left=valid(node.left,left,node.val)
            right=valid(node.right,node.val,right)
            return left and right
        return valid(root,float('-inf'),float('inf'))
        