class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        l = len(s)
        dp = [True] + [False] * l
        for i in range(1, l + 1):
            for w in wordDict:
                st = i - len(w)
                if st >= 0 and dp[st] and s[st:i] == w:
                    dp[i] = True
                    break
        return dp[-1]