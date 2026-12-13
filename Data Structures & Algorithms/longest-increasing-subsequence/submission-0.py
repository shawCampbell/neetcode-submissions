class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = [1]*len(nums)
        max_res = 0
        for k in range(len(nums)):
            for i in range(k):
                if nums[i] == nums[k]:
                    continue
                if nums[i] < nums[k]:
                    dp[k] = max(1+dp[i], dp[k])
        return max(dp)
                