
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        left = [1] * n
        right = [1] * n

        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left)

        for i in range(n):
            # Replace nums[i] and extend from the left
            if i > 0:
                ans = max(ans, left[i - 1] + 1)

            # Replace nums[i] and extend from the right
            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)

            # Replace nums[i] to connect both sides
            if i > 0 and i < n - 1:
                if nums[i - 1] <= nums[i + 1]:
                    ans = max(ans, left[i - 1] + 1 + right[i + 1])

        return ans
