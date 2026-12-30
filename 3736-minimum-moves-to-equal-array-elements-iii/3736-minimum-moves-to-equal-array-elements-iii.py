class Solution:
    def minMoves(self, nums: List[int]) -> int:
        maxe=max(nums)

        return maxe*len(nums)-sum(nums)