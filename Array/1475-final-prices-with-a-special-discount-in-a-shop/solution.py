class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        stack = []             # stores indices
        ans = prices.copy()    # default = full price (no discount)

        for i in range(len(prices)):
            while stack and prices[i]<=prices[stack[-1]]:
                past_index = stack.pop()
                ans[past_index] = prices[past_index] - prices[i]
            stack.append(i)
        return ans
