class NumArray:

    def __init__(self, nums: list[int]):
        self.p_sum = [0]

        for num in nums:
            self.p_sum.append(self.p_sum[-1] + num)

    def sumRange(self, left: int, right: int) -> int:
        return self.p_sum[right+1] - self.p_sum[left]