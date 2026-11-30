class Solution:
    def rob(self, nums: List[int]) -> int:
        # [2, 1, 1, 2]
        # [2, 2, 3, 4]

        dp = [0]*(len(nums)+2)
        for i in range(2, len(dp)):
            dp[i] = max(nums[i-2] + dp[i-2], dp[i-1])
        return dp[-1]
