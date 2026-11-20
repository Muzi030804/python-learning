"""
设计一种算法，收集某支股票的每日价格报价，并返回该股票当前日期的 价格跨度。

股票在某一天的 价格跨度 是指：从当天开始向前，连续的股票价格小于或等于当天价格的最大天数。

例如，如果股票过去四天的价格为 [7,2,1,2]，今天的价格为 2，那么今天的价格跨度为 4，
因为从今天开始向前，有连续 4 天的股票价格小于或等于 2。
同样，如果股票过去四天的价格为 [7,34,1,2]，今天的价格为 8，那么今天的价格跨度为 3，
因为从今天开始向前，有连续 3 天的股票价格小于或等于 8。
实现 StockSpanner 类：

StockSpanner() 初始化该类的对象。
int next(int price) 给定今天的股票价格 price，返回今天股票价格的 价格跨度。
"""
from typing import List


class StockSpanner:

    def __init__(self):
        self.wait_stack: List[int] = []
        self.prices = []
        self.counts = []

    def next(self, price: int) -> int:
        count = 1
        while self.wait_stack and price >= self.prices[self.wait_stack[-1]]:
            count += self.counts[self.wait_stack.pop()]
        self.prices.append(price)
        self.wait_stack.append(len(self.prices) - 1)
        self.counts.append(count)
        return self.counts[-1]


s = StockSpanner()
print(s.next(100))
print(s.next(80))
print(s.next(60))
print(s.next(70))
print(s.next(60))
print(s.next(75))
print(s.next(85))