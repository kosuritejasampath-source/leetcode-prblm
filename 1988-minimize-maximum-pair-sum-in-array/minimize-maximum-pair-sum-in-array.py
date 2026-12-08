class Solution:
    def minPairSum(self, nums: List[int]) -> int:
        nums.sort()
        left=0
        right=len(nums)-1
        maximum=0
        while(left<right):
            total=nums[left]+nums[right]
            maximum=max(maximum,total)
            left+=1
            right-=1
        return maximum