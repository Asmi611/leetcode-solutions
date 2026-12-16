class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n=len(nums)
        for i in range(len(nums)):
            if i not in nums:
                n=i

        return n