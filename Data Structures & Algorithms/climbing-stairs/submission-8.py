class Solution:
    def climbStairs(self, n: int) -> int:

        # x(n) = {
        #   1 if n == 1
        #   2 if n == 2
        #   else x(n-1) + x(n-2)
        # {

        # [1, 2, 3, 4]
        if n == 1:
            return 1
        if n == 2:
            return 2

        one, two = 1, 2
        for num in range(3, n+1):
            temp = two
            two = two + one
            one = temp 
            
        return two




