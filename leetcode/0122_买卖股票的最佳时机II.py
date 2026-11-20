
def func( prices: list[int]) -> int:
    max_profit = 0
    slow, fast = 0, 0
    while fast < len(prices) - 1:
        if prices[fast] < prices[fast + 1]:
            if fast + 1 == len(prices) - 1:
                max_profit = max_profit + prices[fast+1] - prices[slow]
                break
            fast += 1

        else:
            max_profit = max_profit + prices[fast] - prices[slow]
            fast = fast + 1
            slow = fast
    return max_profit


print(func([7,1,5,3,6,4]))
print(func([7,5,4]))
print(func([1,2,3,4,5]))
