"""
给定一个只包括 '('，')'，'{'，'}'，'['，']' 的字符串 s ，判断字符串是否有效。
有效字符串需满足：
左括号必须用相同类型的右括号闭合。
左括号必须以正确的顺序闭合。
每个右括号都有一个对应的相同类型的左括号。
"""

def func( s: str) -> bool:
    stack = []

    for c in s:
        if c == '(':
            stack.append(c)
        elif c == '{':
            stack.append(c)
        elif c == '[':
            stack.append(c)
        elif c == ')':
            if stack == [] or stack.pop() != '(':
                return False
        elif c == ']':
            if stack == [] or stack.pop() != '[' :
                return False
        elif c == '}':
            if stack == [] or stack.pop() != '{' :
                return False
    if not stack:
        return True
    return False

print(func("()[]{}"))
print(func('['))
print(func("([)]"))