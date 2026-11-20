"""
请你仅使用两个队列实现一个后入先出（LIFO）的栈，并支持普通栈的全部四种操作（push、top、pop 和 empty）。
实现 MyStack 类：
void push(int x) 将元素 x 压入栈顶。
int pop() 移除并返回栈顶元素。
int top() 返回栈顶元素。
boolean empty() 如果栈是空的，返回 true ；否则，返回 false 。
"""
from collections import deque

class MyStack:

    def __init__(self):
        self.queue1 = deque()
        self.queue2 = deque()
    def push(self, x: int) -> None:
        self.queue1.append(x)

    def pop(self) -> int:
        res = 0
        if self.queue1:
            for i in range(len(self.queue1)-1):
                self.queue2.append(self.queue1.popleft())
            res = self.queue1.popleft()
        else:
            for i in range(len(self.queue2)-1):
                self.queue1.append(self.queue2.popleft())
            res = self.queue2.popleft()
        return res

    def top(self) -> int:
        res = 0
        if self.queue1:
            for i in range(len(self.queue1)-1):
                self.queue2.append(self.queue1.popleft())
            res = self.queue1[0]
            self.queue2.append(self.queue1.popleft())
        else:
            for i in range(len(self.queue2)-1):
                self.queue1.append(self.queue2.popleft())
            res = self.queue2[0]
            self.queue1.append(self.queue2.popleft())
        return res

    def empty(self) -> bool:
        if self.queue1 or self.queue2:
            return False
        else:
            return True
s = MyStack()
print(s.queue1)
print(s.queue2)
s.push(1)
print(s.queue1)
print(s.queue2)
print("----")
s.push(2)
print(s.queue1)
print(s.queue2)
print("----")
print(s.top())
print(s.queue1)
print(s.queue2)
print("----")
print(s.pop())
print(s.queue1)
print(s.queue2)
print("----")
print(s.empty())
print(s.queue1)
print(s.queue2)
# stack = MyStack()
# stack.push(1)
# stack.push(2)
# stack.push(3)
# stack.push(4)
# stack.push(5)
# print(stack.queue1)
# print(stack.queue2)
