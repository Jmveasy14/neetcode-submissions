class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        left = 0 
        right = 1
        while left <= right and right < len(prices):
            if prices[left] < prices[right] and left != right:
                curr_profit = prices[right] - prices[left]
                max_profit = max(max_profit,curr_profit)
            

            elif prices[right] <= prices[left]:
                left = right
            
            right+=1
        
        return max_profit


