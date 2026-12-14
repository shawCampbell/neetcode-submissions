class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        f = {}
        for n in nums:
            if n in f:
                f[n] += 1
            else:
                f[n] = 1

        for k,v in f.items():
            if v > 1:
                return True
        return False