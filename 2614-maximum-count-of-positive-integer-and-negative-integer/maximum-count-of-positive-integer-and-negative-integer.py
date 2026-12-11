class Solution:
    def maximumCount(self, nums: list[int]) -> int:
        left=0
        right=len(nums)-1
        pos=0
        neg=0
        while(left<=right):
            mid=(left+right)//2
            if(nums[mid]<0):
                left=mid+1
            else:
                right=mid-1
        neg=left

        left=0
        right=len(nums)-1
        while(left<=right):
            mid=(left+right)//2
            if(nums[mid]<=0):
                left=mid+1
            else:
                right=mid-1
        pos=len(nums)-left
        return max(pos,neg)
