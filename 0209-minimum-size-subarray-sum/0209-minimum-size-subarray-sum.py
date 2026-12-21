class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left=0
        total=0
        ans=float("inf")
        for right in range(len(nums)):
            total+=nums[right]
            while total>=target:
                ans=min(ans,right-left+1)
                total=total-nums[left]
                left+=1
        return ans if ans!=float('inf') else 0

