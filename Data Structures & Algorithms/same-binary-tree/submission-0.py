# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if not p and not q:
            return True
        if not p and q:
            return False
        if p and not q:
            return False
        
        queueP = []
        resultP = []
        queueP.append(p)
        queueQ = []
        resultQ = []
        queueQ.append(q)
        level = 0
        while queueP and queueQ:
            resultP.append([])
            for _ in range(len(queueP)):
                delNode = queueP.pop(0)
                if not delNode:
                    resultP[level].append(delNode)
                else:
                    resultP[level].append(delNode.val)
                    left = delNode.left
                    right = delNode.right
                    queueP.append(left)
                    queueP.append(right)
            resultQ.append([])
            for _ in range(len(queueQ)):
                delNode = queueQ.pop(0)
                if not delNode:
                    resultQ[level].append(delNode)
                else:
                    resultQ[level].append(delNode.val)
                    left = delNode.left
                    right = delNode.right
                    queueQ.append(left)
                    queueQ.append(right)
            if resultP != resultQ:
                return False
            level += 1
        return resultP == resultQ