class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        d={}
        stack=[]
        for e in nums2:
            while stack and e>stack[-1]:
                element=stack.pop()
                d[element]=e
            stack.append(e)
        result=[]
        for i in nums1:
            result.append(d.get(i,-1))
        return result