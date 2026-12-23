class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        self.result=[]
        self.curr=[]
        def backtracking(index):
            if index==len(nums):
                self.result.append(self.curr.copy())
                return
            #choice:1 include the element
            self.curr.append(nums[index])
            backtracking(index+1)
            self.curr.pop()

            #choice :2 exclude the element
            backtracking(index+1)
        backtracking(0)
        return self.result   