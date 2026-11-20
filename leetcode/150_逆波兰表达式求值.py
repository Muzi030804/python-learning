"""
给你一个字符串数组 tokens ，表示一个根据 逆波兰表示法 表示的算术表达式。

请你计算该表达式。返回一个表示表达式值的整数。

注意：

有效的算符为 '+'、'-'、'*' 和 '/' 。
每个操作数（运算对象）都可以是一个整数或者另一个表达式。
两个整数之间的除法总是 向零截断 。
表达式中不含除零运算。
输入是一个根据逆波兰表示法表示的算术表达式。
答案及所有中间计算结果可以用 32 位 整数表示。
"""
from typing import List
def func( tokens: List[str]) -> int:
    tokens_list = []
    for i in range(len(tokens)):
        if tokens[i] not in ['+', '-', '*', '/']:
            tokens_list.append(int(tokens[i]))
        else:
            if tokens[i] == '+':
                tokens_list.append(tokens_list.pop()+tokens_list.pop())
            elif tokens[i] == '-':
                tokens_list.append(tokens_list.pop()-tokens_list.pop())
            elif tokens[i] == '*':
                tokens_list.append(tokens_list.pop()*tokens_list.pop())
            elif tokens[i] == '/':
                num1 = tokens_list.pop()
                num2 = tokens_list.pop()
                tokens_list.append(int(num2/num1))
    return tokens_list[0]

# print(func(tokens = ["2","1","+","3","*"]))
# print(func(tokens = ["4","13","5","/","+"]))
print(func(tokens = ["10","6","9","3","+","-11","*","/","*","17","+","5","+"]))