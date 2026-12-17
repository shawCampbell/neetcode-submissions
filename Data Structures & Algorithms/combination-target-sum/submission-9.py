class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        sum_list = []
        res = []
        dp = set()

        def dfs(i):
            s = sum(sum_list)
            if s in dp:
                return False
            if s > target:
                dp.add(s)
                return
            if i == len(nums):
                if s == target:
                    res.append(sum_list.copy())
                return
            
            sum_list.append(nums[i])
            dfs(i)
            sum_list.pop()
            dfs(i+1)
    
        dfs(0)
        return res