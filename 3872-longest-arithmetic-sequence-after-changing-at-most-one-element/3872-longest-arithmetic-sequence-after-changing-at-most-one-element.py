
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        left = [1] * n
        right = [1] * n

        # Longest arithmetic subarray ending at i
        for i in range(1, n):
            left[i] = 2

            if i >= 2 and nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                left[i] = left[i-1] + 1

        # Longest arithmetic subarray starting at i
        for i in range(n-2, -1, -1):
            right[i] = 2

            if i+2 < n and nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                right[i] = right[i+1] + 1

        ans = max(max(left), max(right))

        # Replace first element
        ans = max(ans, right[1] + 1)

        # Replace last element
        ans = max(ans, left[n-2] + 1)

        # Replace middle element
        for i in range(1, n-1):

            # At least one side can always be extended
            ans = max(ans, left[i-1] + 1)
            ans = max(ans, right[i+1] + 1)

            diff = nums[i+1] - nums[i-1]

            if diff % 2 != 0:
                continue

            d = diff // 2

            l = 1
            r = 1

            if i >= 2 and nums[i-1] - nums[i-2] == d:
                l = left[i-1]

            if i+2 < n and nums[i+2] - nums[i+1] == d:
                r = right[i+1]

            ans = max(ans, l + 1 + r)

        return ans
