class Solution:
    def diStringMatch(self, s: str) -> list[int]:
        n=len(s)
        perm=[]
        for i in range(0,n+1):
            perm.append(i)
        left=0
        right=n
        result=[]
        for i in range(n):
            if(s[i]=="I"):
                result.append(perm[left])
                left+=1
            else:
                result.append(perm[right])
                right-=1
        result.append(perm[left])
        return result