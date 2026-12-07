class Solution:
    def maxCoins(self, nums: list[int]) -> int:
        n = len(nums)
        nums = [1] + nums + [1]
        m = len(nums)
        dp = [[0]*m for i in range(m)]
        for i in range(n,0,-1):
            for j in range(1,m-1):
                if i > j:
                    continue
                maxi = float('-inf')
                for k in range(i,j+1):

                    cost = (nums[i-1] * nums[k] * nums[j+1]) + dp[i][k-1] + dp[k+1][j]
                    maxi = max(maxi,cost)
                    dp[i][j] = maxi
            
            
        
        return dp[1][n]


        # def helper(i,j):

        #     if i > j:
        #         return 0
            
        #     if dp[i][j] != -1:
        #         return dp[i][j]

        #     maxi = float('-inf')
        #     for k in range(i,j+1):

        #         cost = (nums[i-1] * nums[k] * nums[j+1]) + helper(i,k-1) + helper(k+1,j)
        #         maxi = max(maxi,cost)
        #         dp[i][j] = maxi
            
        #     return dp[i][j]
        
        # return helper(1,n)