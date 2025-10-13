# 栈的基本操作示例（入栈、出栈、遍历栈顶）
st = []  # 用列表作为栈st
st.append(1)
st.append(2)
st.append(3)
st.append(4)
while st:  # 栈不空循环
    print("栈顶元素:", st[-1])  # 依次输出4 3 2 1
    print("出栈")
    st.pop()

