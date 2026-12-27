class Solution:
    def maxSumAfterPartitioning(self, arr: list[int], k: int) -> int:
        
        n = len(arr)
        dp = [0]*(n+1)
        for idx in range(n-1,-1,-1):

            maxi = float('-inf')
            ans = float('-inf')
            l = 0
            for j in range(idx,min(n,idx+k)):

                l += 1
                maxi = max(maxi,arr[j])
                total = maxi*l + dp[j+1]
                ans = max(total,ans)
                dp[idx] = ans
            
        
        
        return dp[0]



        # dp = [-1]*n
        # def helper(idx):

        #     if idx == n:
        #         return 0
        #     if dp[idx] != -1:
        #         return dp[idx]
        #     maxi = float('-inf')
        #     ans = float('-inf')
        #     l = 0
        #     for j in range(idx,min(n,idx+k)):

        #         l += 1
        #         maxi = max(maxi,arr[j])
        #         total = maxi*l + helper(j+1)
        #         ans = max(total,ans)
        #         dp[idx] = ans
            
        #     return dp[idx]
        
        # return helper(0)



        # def helper(idx):

        #     if idx == n:
        #         return 0

        #     maxi = float('-inf')
        #     ans = float('-inf')
        #     l = 0
        #     for j in range(idx,min(n,idx+k)):

        #         l += 1
        #         maxi = max(maxi,arr[j])
        #         total = maxi*l + helper(j+1)
        #         ans = max(total,ans)
            
        #     return ans
        
        # return helper(0)


