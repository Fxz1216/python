# 优先队列（小根堆）的基本操作
import heapq

pqu = []  # 定义一个优先队列pqu
heapq.heappush(pqu, 2)  # 进队元素2
heapq.heappush(pqu, 3)  # 进队元素3
heapq.heappush(pqu, 1)  # 进队元素1
while len(pqu) > 0:
    print(heapq.heappop(pqu), end=' ')  # 依次输出1 2 3
print()
