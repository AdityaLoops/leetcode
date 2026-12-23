# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def amountOfTime(self, root: TreeNode | None, start: int) -> int:
        adj = defaultdict(list)

        q = deque([root])

        while q:
            node = q.popleft()
            for child in (node.left, node.right):
                if child:
                    adj[node.val].append(child.val)
                    adj[child.val].append(node.val)
                    q.append(child)
        vis = set()
        ans =0
        q = deque([start])
        vis.add(start)

        while q:
            flag= False
            for _ in range(len(q)):
                x = q.popleft()
                for val in adj[x]:
                    if val not in vis:
                        flag = True
                        vis.add(val)
                        q.append(val)
            if flag:
                ans+=1
        return ans
            