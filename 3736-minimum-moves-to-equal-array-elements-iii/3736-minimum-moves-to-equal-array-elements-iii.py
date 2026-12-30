class Solution:
    def minMoves(self, nums: List[int]) -> int:
        max_val = max(nums)
        moves = 0

        for i in nums:
            if i != max_val:
                moves += (max_val - i)

        return moves