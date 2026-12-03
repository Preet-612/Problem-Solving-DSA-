class Solution:
    def findNumberOfLIS(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [1]*n
        count = [1]*n
        for i in range(n):
            for prev in range(i):

                if nums[prev] < nums[i] and dp[prev]+1 > dp[i]:
                    dp[i] = dp[prev] + 1
                    count[i] = count[prev]
                elif nums[prev] < nums[i] and dp[prev]+1 == dp[i]:
                    count[i] += count[prev]  

        temp = max(dp)
        ans = 0
        for i in range(n):
            if dp[i] == temp:
                ans += count[i]
        return ans