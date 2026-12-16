class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        f_max=sec_max=third_max=float("-inf")
        for i in nums:
            if i in (f_max,sec_max,third_max):
                continue
            if i>f_max:
                third_max=sec_max
                sec_max=f_max
                f_max=i
            elif i>sec_max:
                third_max=sec_max
                sec_max=i
            elif i>third_max:
                third_max=i
        if third_max==float("-inf"):
            return f_max
        else:
            return third_max

        