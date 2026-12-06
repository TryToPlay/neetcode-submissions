# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        queue: list[TreeNode] = []
        result: list[list[TreeNode]] = []
        queue.append(root)
        level: int = 0
        while queue:
            result.append([])
            for _ in range(len(queue)):
                delNode: TreeNode = queue.pop(0)
                result[level].append(delNode.val)
                left: TreeNode|None = delNode.left
                right: TreeNode|None = delNode.right
                if left:
                    queue.append(left)
                if right:
                    queue.append(right)
            level += 1
        return result