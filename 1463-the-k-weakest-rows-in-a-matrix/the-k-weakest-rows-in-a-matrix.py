class Solution:
    def kWeakestRows(self, mat: list[list[int]], k: int) -> list[int]:
        lst=[]
        ans=[]
        for i in range(len(mat)):
            row=mat[i]
            left=0
            right=len(row)-1
            count=len(row)
            while(left<=right):
                mid=(left+right)//2
                if(row[mid]==1):
                    left=mid+1
                else:
                    count=mid
                    right=mid-1
            lst.append([count,i])
        lst.sort()
        for i in range(k):
            ans.append(lst[i][1])
        return ans