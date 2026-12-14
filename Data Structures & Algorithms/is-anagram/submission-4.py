class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False

        f = [0]*26

        for s_c, s_t in zip(s,t):
            f[ord(s_c) - ord('a')] += 1
            f[ord(s_t) - ord('a')] -= 1

        return not any(f)