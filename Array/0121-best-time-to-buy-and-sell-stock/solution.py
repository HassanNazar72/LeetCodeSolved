class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0              # buy day (first index)
        right = 1             # sell day
        current_max = 0       # best profit found so far

        while right < len(prices):
            # If we can make a profit (sell price > buy price)
            if prices[right] > prices[left]:
                profit = prices[right] - prices[left]
                current_max = max(current_max, profit)
            else:
                # Found a cheaper day to buy, move left pointer here
                left = right

            # Always move right to check the next day
            right += 1

        return current_max
