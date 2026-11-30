# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:


        if root is None:
            return []


        res = []

        queue = deque()
        queue.append(root)

        while queue:
            cur_list = []
            for _ in range(len(queue)):
                node = queue.popleft()

                
                
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
                cur_list.append(node.val)
            
            res.append(cur_list)
        return res 
                

        