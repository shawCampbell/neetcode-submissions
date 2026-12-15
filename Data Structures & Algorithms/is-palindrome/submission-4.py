class Solution:
    def isPalindrome(self, s: str) -> bool:
        p1, p2 = 0, len(s)-1

        def alphanumeric(c):
            res1 = (ord('a') <= ord(c) and ord('z') >= ord(c)) 
            res2 = (ord('A') <= ord(c) and ord('Z') >= ord(c)) 
            res3 = (ord('0') <= ord(c) and ord('9') >= ord(c))
            # print(res1, res2, res3)
            return res1 or res2 or res3

        def toLower(c):
            if (ord('A') <= ord(c) and ord('Z') >= ord(c)):
                return chr(ord(c) + (-ord('A') + ord('a')))
            return c
        
        while p1 < p2:
            if not alphanumeric(s[p1]):
                p1 += 1
                continue
            if not alphanumeric(s[p2]):
                p2 -= 1
                continue

            c1, c2 = toLower(s[p1]), toLower(s[p2])
            # print(c1, c2)
            if c1 != c2:
                return False
            p1 += 1
            p2 -= 1

        return True