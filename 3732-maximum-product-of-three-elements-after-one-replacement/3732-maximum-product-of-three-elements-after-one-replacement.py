class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first = second = 0

        for x in nums:
            v = abs(x)
            if v > first:
                first, second = v, first
            elif v > second:
                second = v

        return first * second * 100000