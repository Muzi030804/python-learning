"""
给你一个以字符串表示的非负整数 num 和一个整数 k ，移除这个数中的 k 位数字，使得剩下的数字最小。
请你以字符串形式返回这个最小的数字。
"""

def func( num: str, k: int) -> str:
    wait_stack = []
    if k >= len(num):
        return '0'
    for n in num:
        while len(wait_stack) > 0 and wait_stack[-1] > n and k > 0:
            wait_stack.pop()
            k = k - 1
        wait_stack.append(n)
    while k > 0:
        if wait_stack:
            wait_stack.pop()
        k = k - 1
    ans = ''.join(wait_stack).lstrip('0')
    if ans:
        return ans
    else:
        return '0'

print(func(num = "1432219", k = 3))
print(func(num = "10200", k = 1))
print(func(num = "112", k = 1))
print(func(num = "1563324", k = 3))
print(func("33526221184202197273",19))



                
