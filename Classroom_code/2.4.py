# 双端队列的基本操作（从两端添加、从左端出队并遍历）
from collections import deque

dq = deque()
dq.append(1)
dq.appendleft(2)
dq.append(3)
dq.appendleft(4)
print("右端:", dq[-1])  # 输出:3
while dq:
    print("左端:", dq[0])  # 依次输出4 2 1 3
    print("左端出队")
    dq.popleft()
