class IntList:
    m = 2  # 初始容量
    def __init__(self):
        self.capacity = self.m  # 容量
        self.data = [0] * self.m
        self.length = 0  # 长度

    def Expand(self):
        # 按长度两倍扩大容量
        self.capacity = 2 * self.length
        newdata = [0] * self.capacity
        for i in range(0, self.length):  # 复制全部元素
            newdata[i] = self.data[i]
        self.data = newdata

    def Add(self, e):
        # 添加e
        if self.length == self.capacity:
            self.Expand()
        self.data[self.length] = e
        self.length += 1
