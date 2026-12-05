class Solution:
    def arithmeticTriplets(self, nums: list[int], diff: int) -> int:
        n=len(nums)
        count=0
        for i in range(n):
            j=i+1
            k=j+1
            while(j<n and k<n):
                if(nums[j]-nums[i]<diff):
                    j+=1
                elif(nums[k]-nums[j]<diff):
                    k+=1
                elif(nums[j]-nums[i]==diff and nums[k]-nums[j]==diff):
                    count+=1
                    break
                else:
                    break
        return count