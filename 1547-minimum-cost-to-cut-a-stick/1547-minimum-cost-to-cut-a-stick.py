class Solution:
    def minCost(self, n: int, cuts: list[int]) -> int:
        cuts.sort()
        cuts = [0] + cuts + [n]
        m = len(cuts)
        dp = [[-1]*m for i in range(m)]
        def helper(i,j):

            if i > j:
                return 0
            if dp[i][j] != -1:
                return dp[i][j]
            mini = float('inf')
            for k in range(i,j+1):

                cut = (cuts[j+1] - cuts[i-1]) + helper(i,k-1) + helper(k+1,j)
                mini = min(mini,cut)
                dp[i][j] = mini
            return dp[i][j]

        return helper(1,len(cuts)-2)