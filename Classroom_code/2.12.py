from collections import deque

class Solution:
    def isCompleteTree(self, root) -> bool:
        ans = True  # 标记是否为完全二叉树
        bj = True   # 标记是否所有结点均有左右孩子
        qu = deque()  # 用于层序遍历的队列
        qu.append(root)  # 根结点入队
        while qu:
            p = qu.popleft()  # 取出队首结点
            if p.left is None:  # 左孩子为空
                bj = False
                if p.right is not None:  # 左空右不空，违反完全二叉树规则
                    ans = False
            else:  # 左孩子不为空
                if bj:
                    qu.append(p.left)  # 左孩子入队
                    if p.right is None:
                        bj = False
                    else:
                        qu.append(p.right)  # 右孩子入队
                else:  # 前面已出现缺孩子的结点，当前结点有左孩子，违反规则
                    ans = False
        return ans
