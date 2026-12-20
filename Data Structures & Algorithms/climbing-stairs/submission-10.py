class Solution:
    def climbStairs(self, n: int) -> int:
        
        dp = [i for i in range(n)]
        ready = [False for i in range(n)]
        def dfs(x):
            if x == n:
                return 1
            if x > n:
                return 0
            if ready[x]:
                return dp[x]
            res = 0
            for s in [1, 2]:
                res += dfs(x+s)
            ready[x] = True
            dp[x] = res
            return res
        return dfs(0)
            

            