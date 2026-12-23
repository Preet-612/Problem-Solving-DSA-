class Solution:
    def minCut(self, s: str) -> int:

        n = len(s)

        pal = [[False] * n for _ in range(n)]

        for i in range(n-1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j]:
                    if j-i <= 2 or pal[i+1][j-1]:
                        pal[i][j] = True

        dp = [0] * (n+1)

        for i in range(n-1, -1, -1):

            mini = float('inf')

            for j in range(i, n):
                if pal[i][j]:
                    cost = 1 + dp[j+1]
                    mini = min(mini, cost)

            dp[i] = mini

        return dp[0] - 1


        # def check(st):
        #     i = 0
        #     j = len(st)-1

        #     while i < j:
        #         if st[i] == st[j]:
        #             i += 1
        #             j -= 1
        #         else:
        #             return False
        #     return True

        # def helper(idx):
        #     if idx == n:
        #         return 0
                
        #     if dp[idx] != -1:
        #         return dp[idx]

        #     temp = ""
        #     mini = float('inf')
        #     for i in range(idx,n):
        #         temp += s[i]
        #         if check(temp):
        #             cost = 1 + helper(i+1)
        #             mini = min(cost,mini)
        #             dp[idx] = mini
        
        #     return dp[idx]
        
        # return helper(0)-1