class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
          
        dp = {}
        word_set = set(wordDict)
        prefix_set = set()
        for st in wordDict:
            for i in range(len(st)):
                prefix_set.add(st[:i+1])
        #print(prefix_set)

        def dfs(i, cur):
            if i == len(s):
                return cur == ""
            if (cur+s[i] not in prefix_set):
                return False
            if cur in dp:
                return dp[cur]

            if cur+s[i] in word_set:
                if dfs(i+1, ""):
                    dp[cur] = True
                    return True
            if cur+s[i] in prefix_set:
                if dfs(i+1, cur+s[i]):
                    dp[cur] = True
                    return True
            dp[cur+s[i]] = False
            return False

        return dfs(0, "")