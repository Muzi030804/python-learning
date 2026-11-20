"""
nums1 中数字 x 的 下一个更大元素 是指 x 在 nums2 中对应位置 右侧 的 第一个 比 x 大的元素。

给你两个 没有重复元素 的数组 nums1 和 nums2 ，下标从 0 开始计数，其中nums1 是 nums2 的子集。

对于每个 0 <= i < nums1.length ，找出满足 nums1[i] == nums2[j] 的下标 j ，
并且在 nums2 确定 nums2[j] 的 下一个更大元素 。如果不存在下一个更大元素，那么本次查询的答案是 -1 。

返回一个长度为 nums1.length 的数组 ans 作为答案，满足 ans[i] 是如上所述的 下一个更大元素 。
"""
def func( nums1: list[int], nums2: list[int]) -> list[int]:
    wait_stack = []
    dic = {nums2[i]:-1 for i in range(len(nums2))}
    for num in nums2:
        while wait_stack and num > wait_stack[-1] :
            dic[wait_stack.pop()] = num
        wait_stack.append(num)
    ans = [dic[num] for num in nums1]
    return ans

print(func(nums1 = [4,1,2], nums2 = [1,3,4,2]))


