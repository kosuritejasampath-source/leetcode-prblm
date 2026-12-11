class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        m=len(grid)
        n=len(grid[0])
        count=0
        for row in grid:
            left=0
            right=n-1
            ans=n
            while(left<=right):
                mid=(left+right)//2
                if(row[mid]<0):
                    right=mid-1
                    ans=mid
                else:
                    left=mid+1
            count+=n-ans
        return count