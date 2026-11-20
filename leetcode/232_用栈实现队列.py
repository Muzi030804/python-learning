"""
请你仅使用两个栈实现先入先出队列。队列应当支持一般队列支持的所有操作（push、pop、peek、empty）：

实现 MyQueue 类：

void push(int x) 将元素 x 推到队列的末尾
int pop() 从队列的开头移除并返回元素
int peek() 返回队列开头的元素
boolean empty() 如果队列为空，返回 true ；否则，返回 false
说明：

你 只能 使用标准的栈操作 —— 也就是只有 push to top, peek/pop from top, size, 和 is empty 操作是合法的。
你所使用的语言也许不支持栈。你可以使用 list 或者 deque（双端队列）来模拟一个栈，只要是标准的栈操作即可。
"""


class MyQueue:

    def __init__(self):
        self.queue1 = []
        self.queue2 = []
    def push(self, x: int) -> None:
        self.queue1.append(x)
        if not self.queue2:
            while self.queue1:
                cur = self.queue1.pop()
                self.queue2.append(cur)



    def pop(self) -> int:
        res = self.queue2.pop()
        return res
    def peek(self) -> int:
        if not self.queue2:
            while self.queue1:
                cur = self.queue1.pop()
                self.queue2.append(cur)
        return self.queue2[len(self.queue2)-1]
    def empty(self) -> bool:
        if self.queue1 or self.queue2:
            return False
        else:
            return True

obj = MyQueue()
print(obj.queue1)
print(obj.queue2)
obj.push(1)
obj.push(2)
print(obj.queue1)
print(obj.peek())
obj.pop()
print(obj.queue1)
print(obj.empty())