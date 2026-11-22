class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        s = nums[0]
        ms = nums[0]
        for i in range(1, len(nums)):
            if s < 0:
                s = 0
            s = s + nums[i]
            ms = max(s, ms)
        return ms