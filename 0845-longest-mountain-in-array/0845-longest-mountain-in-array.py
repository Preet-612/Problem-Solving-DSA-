from bisect import bisect_left
class Solution:
    def longestMountain(self, arr: list[int]) -> int:
        n = len(arr)

        dp = [0] * n
        dp2 = [0] * n

        for i in range(1, n):
            if arr[i] > arr[i-1]:
                dp[i] = dp[i-1] + 1

        for i in range(n-2, -1, -1):
            if arr[i] > arr[i+1]:
                dp2[i] = dp2[i+1] + 1

        ans = 0

        for i in range(n):
            if dp[i] > 0 and dp2[i] > 0:
                ans = max(ans, dp[i] + dp2[i] + 1)

        return ans