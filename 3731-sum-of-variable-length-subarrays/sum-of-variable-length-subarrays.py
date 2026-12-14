class Solution:
    def subarraySum(self, nums: List[int]) -> int:
        n=len(nums)
        prefix=[0]*n
        prefix[0]=nums[0]
        for i in range(1,n):
            prefix[i]=prefix[i-1]+nums[i]
        ans=0
        for i in range(n):
            start=max(0,i-nums[i])
            if(start==0):
                ans+=prefix[i]
            else:
                ans+=prefix[i]-prefix[start-1]
        return ans 