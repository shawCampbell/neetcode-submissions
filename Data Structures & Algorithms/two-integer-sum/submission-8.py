class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_map = {}
        for i, n in enumerate(nums):
            if n not in num_map:
                num_map[n] = [i]
            else:
                num_map[n].append(i)

        for i, n in enumerate(nums):
            diff = target - n
            if diff in num_map:
                for j in num_map[diff]:
                    if j != i:
                        return [i, j]
        