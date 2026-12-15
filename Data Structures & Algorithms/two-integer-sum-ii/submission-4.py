class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        p1, p2 = 0, len(numbers)-1
        nums = numbers

        add = nums[p1] + nums[p2]
        while add != target:
            if add < target:
                p1 += 1
            else:
                p2 -= 1
            add = nums[p1] + nums[p2]
        return [p1+1,p2+1]

