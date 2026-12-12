class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        # x(i) = 
        # {
        #   min(c[i] + x[i-1], c[i] + x[i-2])
        # }

        n1, n2 = 0, 0
        for i in range(len(cost)):
            temp = n2
            n2 = min(cost[i] + n1, cost[i] + n2)
            n1 = temp
        return min(n1, n2)