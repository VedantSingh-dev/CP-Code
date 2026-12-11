class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        dp0 = 0  
        dp1 = 0  

        for ch in t:
            if dp1 < n and s[dp1] == ch:
                dp1 += 1
            dp1 = max(dp1, min(n, dp0 + 1))
            if dp1 == n:
                return True
            if dp0 < n and s[dp0] == ch:
                dp0 += 1

        return False