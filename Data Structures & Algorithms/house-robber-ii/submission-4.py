class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) == 2:
            return max(nums)
        if len(nums) == 1:
            return nums[0]
        
        def dp(nums):
            ptr1, ptr2 = nums[0], max(nums[0], nums[1])
            for i in range(2, len(nums)):
                temp = ptr2
                ptr2 = max(nums[i] + ptr1, ptr2)
                ptr1 = temp
            return ptr2
        
        return max(dp(nums[1:]), dp(nums[:-1]))