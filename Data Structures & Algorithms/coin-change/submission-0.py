class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        val = [float('inf')]*(amount+1)
        val[0] = 0
        for x in range(amount+1):
            for c in coins:
                if (x - c >= 0):
                    val[x] = min(val[x], 1 + val[x-c])
        return val[-1] if val[-1] != float('inf') else -1