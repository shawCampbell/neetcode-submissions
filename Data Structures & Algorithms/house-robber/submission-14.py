class Solution:
    def rob(self, nums: List[int]) -> int:
        
        # x(i) = 
        # {
        #   max(nums[i] + x(i-2), x(i-1))
        # }

        n1, n2 = 0, 0
        for i in range(len(nums)):
            temp = n2
            n2 = max(n1 + nums[i], n2)
            n1 = temp
        return n2