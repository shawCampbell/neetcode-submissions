class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        res = 0
        seen = set()
        l, r = 0, 0
        while r in range(len(s)):
            if s[r] in seen:
                seen.remove(s[l])
                l += 1
            else:
                res = max(res, r - l + 1)
                seen.add(s[r])
                r += 1
        return res