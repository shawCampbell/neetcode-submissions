class Solution:
    def isValid(self, s: str) -> bool:
        
        st = []
        br_map = {
            '[': ']',
            '(': ')',
            '{': '}'
        }

        for c in s:
            if c in br_map:
                st.append(c)
            elif not st:
                return False
            elif br_map[st[-1]] != c:
                return False
            else:
                st.pop()
        
        return not st