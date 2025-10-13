# 第k大元素类的初始化（小根堆实现，部分逻辑）
import heapq

class KthLargest:
    def __init__(self, k, nums):  # 构造函数
        self.minpq = []  # 小根堆
        self.K = k
        n = len(nums)
        if n < k:
            for i in range(0, n):
                heapq.heappush(self.minpq, nums[i])
        # （注：完整逻辑需补充后续处理，此处为图片中提取的初始化部分）
