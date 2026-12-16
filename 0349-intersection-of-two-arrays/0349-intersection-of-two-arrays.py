class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        l1=set(nums1)
        l2=set(nums2)
        return list(l1&l2)