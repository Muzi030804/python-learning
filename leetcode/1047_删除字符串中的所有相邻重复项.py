"""
给出由小写字母组成的字符串 s，重复项删除操作 会选择两个相邻且相同的字母，并删除它们。
在 s 上反复执行重复项删除操作，直到无法继续删除。
在完成所有重复项删除操作后返回最终的字符串。答案保证唯一。
"""

def func( s: str) -> str:
    list_s = list(s)
    slow, fast = 0, 1
    if len(list_s) == 1:
        return list_s[0]
    while fast < len(list_s):
        if list_s[fast] == list_s[slow]:
            list_s.pop(fast)
            list_s.pop(slow)
            if slow != 0:
                fast -= 1
                slow -= 1
        else:
            slow += 1
            fast += 1
    return ''.join(list_s)
print(func("abbaca"))
print(func(s = "azxxzy"))
