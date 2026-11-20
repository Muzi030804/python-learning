"""
设计一个支持 push ，pop ，top 操作，并能在常数时间内检索到最小元素的栈。

实现 MinStack 类:

MinStack() 初始化堆栈对象。
void push(int value) 将元素 value 推入堆栈。
void pop() 删除堆栈顶部的元素。
int top() 获取堆栈顶部的元素。
int getMin() 获取堆栈中的最小元素。
"""

class MinStack:

    def __init__(self):
        self.stack = []
        self.min = []
    def push(self, value: int) -> None:
        self.stack.append(value)
        if self.min:
            self.min.append(min(self.min[-1], self.stack[-1]))
        else:
            self.min.append(value)

    def pop(self) -> None:
        self.stack.pop()
        self.min.pop()

    def top(self) -> int:
        return self.stack[-1]
    def getMin(self) -> int:
        return self.min[-1]
minStack = MinStack()
minStack.push(-2)
minStack.push(0)
minStack.push(-3)
print(minStack.getMin())
minStack.pop()
print(minStack.top())
print(minStack.getMin())