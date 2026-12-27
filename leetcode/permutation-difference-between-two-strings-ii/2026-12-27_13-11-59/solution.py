class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:

        dic = {}
        for i in s:
            dic[i] = []
        for i in range(len(s)):
            dic[s[i]].append(i)

        dic1 = {}
        for i in t:
            dic1[i] = []
        for i in range(len(t)):
            dic1[t[i]].append(i)

        ans = 0

        ele = list(dic.keys())

        for i in ele:
            a = sorted(dic[i])
            b = sorted(dic1[i])

            for j in range(len(a)):
                ans += abs(a[j] -  b[j])
        return ans

    
        