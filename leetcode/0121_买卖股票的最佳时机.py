
def func(prices: list[int]) -> int:
    # for i in range(len(prices)):
    #     for j in range(i+1, len(prices)):
    #         m = 0
    #         if prices[i] < prices[j]:
    #             max_profit = max(max_profit, prices[j] - prices[i])
    min_price = float("inf")
    max_profit = 0
    for price in prices:
        min_price = min(min_price, price)
        max_profit = max(max_profit, price - min_price)

    return max_profit



print(func([7,1,5,3,6,4]))
print(func([7,5,4]))
