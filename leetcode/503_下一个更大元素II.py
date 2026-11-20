"""
给定一个循环数组 nums （ nums[nums.length - 1] 的下一个元素是 nums[0] ），
返回 nums 中每个元素的 下一个更大元素 。

数字 x 的 下一个更大的元素 是按数组遍历顺序，这个数字之后的第一个比它更大的数，
这意味着你应该循环地搜索它的下一个更大的数。如果不存在，则输出 -1 。
"""

def func( nums: list[int]) -> list[int]:
    wait_stack = []
    ans = [-1] * len(nums)
    count = 0
    while count < 2*len(nums):
        index = count%len(nums)
        while wait_stack and nums[wait_stack[-1]] < nums[index]:
            ans[wait_stack.pop()] = nums[index]
        if index < len(nums):
            wait_stack.append(index)
        count += 1
    return ans
print(func(nums = [1,2,3,4,3]))
