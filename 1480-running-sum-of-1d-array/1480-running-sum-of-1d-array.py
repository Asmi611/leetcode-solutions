class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        running_sum = []

        for i in range(len(nums)):
            if i == 0:
                running_sum.append(nums[i])
            else:
                running_sum.append(running_sum[i-1] + nums[i])

        return running_sum