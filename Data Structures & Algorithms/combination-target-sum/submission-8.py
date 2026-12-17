class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        sum_list = []
        res = []

        def dfs(i):
            if sum(sum_list) > target:
                return
            if i == len(nums):
                if sum(sum_list) == target:
                    res.append(sum_list.copy())
                return
            
            sum_list.append(nums[i])
            dfs(i)
            sum_list.pop()
            dfs(i+1)
    
        dfs(0)
        return res