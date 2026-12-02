from math import inf


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        biggest_profit = 0
        cheapest_price = inf

        for price in prices:
            if price <= cheapest_price:
                cheapest_price = price
            else:
                profit = price - cheapest_price
                if profit > biggest_profit:
                    biggest_profit = profit

        return biggest_profit




