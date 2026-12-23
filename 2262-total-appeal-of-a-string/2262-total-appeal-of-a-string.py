class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last = [-1] * 26
        ans = 0

        for i in range(n):
            idx = ord(s[i]) - ord('a')

            ans += (i - last[idx]) * (n - i)

            last[idx] = i

        return ans