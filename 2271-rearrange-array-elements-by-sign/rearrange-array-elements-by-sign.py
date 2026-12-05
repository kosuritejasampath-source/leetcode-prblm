class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        positive=[]
        negative=[]
        result=[]
        for i in range(len(nums)):
            if(nums[i]>0):
                positive.append(nums[i])
            else:
                negative.append(nums[i])
        for i in range(len(nums)//2):
            result.append(positive[i])
            result.append(negative[i])
        return result