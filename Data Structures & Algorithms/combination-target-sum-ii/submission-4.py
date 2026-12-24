class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        combination = []
        res = []
        candidates.sort()

        def dfs(i):
            if sum(combination) > target:
                return
            if i == len(candidates):
                if sum(combination) == target:
                    res.append(combination.copy())
                return
            
            j = i
            while True:
                if j+1 < len(candidates) and candidates[j+1] == candidates[i]:
                    j += 1
                else:
                    break
            
            for k in range(j-i+1):
                combination.append(candidates[i])
                dfs(j+1)
            for k in range(j-i+1):
                combination.pop()
            dfs(j+1)

        dfs(0)
        return res
                