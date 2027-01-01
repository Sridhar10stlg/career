"""
LeetCode #122: Best Time to Buy and Sell Stock II

Problem:
You are given an integer array prices where prices[i] is the price of a
given stock on the ith day.

On each day, you may decide to buy and/or sell the stock. However, you
can buy it then immediately sell it on the same day. Also, you are allowed
to perform any number of transactions but can hold at most one share of
the stock at any time.

Find and return the maximum profit you can achieve.

Constraints:
1 <= prices.length <= 30,000
0 <= prices[i] <= 10,000

Examples:
Input:
    prices = [7, 1, 5, 3, 6, 4]

Output:
    7

Explanation:
    Buy on day 2 (price = 1) and sell on day 3 (price = 5), profit = 4.
    Then buy on day 4 (price = 3) and sell on day 5 (price = 6),
    profit = 3. Total profit is 7.

Input:
    prices = [1, 2, 3, 4, 5]

Output:
    4

Explanation:
    Buy on day 1 (price = 1) and sell on day 5 (price = 5), profit = 4.

Approach:
The first solution walks through the prices, buying at each valley and
selling at the next peak, and adds up the profit of each trade. A single
price returns 0 straight away.

The optimized solution adds every rise in price from one day to the next.

Complexity:
Time: O(n)
Space: O(1)

Patterns:
- Array Traversal
- Greedy
- Peak and Valley
"""

from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        if n == 1:
            return 0
        result = 0
        buy = None

        for i in range(n):

            # Detect a valley (buy)
            if i == 0:
                if prices[i] <= prices[i + 1]:
                    buy = prices[i]

            elif i == n - 1:
                if prices[i] <= prices[i - 1]:
                    buy = prices[i]

            elif prices[i] <= prices[i - 1] and prices[i] <= prices[i + 1]:
                buy = prices[i]

            # Detect a peak (sell)
            if i == 0:
                if prices[i] >= prices[i + 1]:
                    sell = prices[i]
                    if buy is not None:
                        result += sell - buy
                        buy = None

            elif i == n - 1:
                if prices[i] >= prices[i - 1]:
                    sell = prices[i]
                    if buy is not None:
                        result += sell - buy
                        buy = None

            elif prices[i] >= prices[i - 1] and prices[i] >= prices[i + 1]:
                sell = prices[i]
                if buy is not None:
                    result += sell - buy
                    buy = None

        return result

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        result = 0
        l = len(prices)
        for i in range(1, l):
            if prices[i]>prices[i-1]:
                result = result + prices[i] - prices[i-1]

        return result
