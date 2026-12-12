class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) == 1:
            return nums[0]
        
        def dp(j):
            n1, n2 = 0, 0
            li = nums[j+1:] if j == 0 else nums[:j]
            print(li)
            for i,n in enumerate(li):
                temp = n2
                n2 = max(n2, n + n1)
                n1 = temp
            return n2

        return max(dp(0), dp(len(nums)-1))