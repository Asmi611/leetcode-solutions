class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq={}
        for i in nums:
            freq[i]=freq.get(i,0)+1
        result=[]
        for key,value in freq.items():
            result.append([key,value])
        result=sorted(result, key=lambda x:x[1],reverse=True)
        ans=[]
        for i in range(k):
            ans.append(result[i][0])
        return ans