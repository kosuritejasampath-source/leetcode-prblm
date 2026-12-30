class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        s=list(dict.fromkeys(arr))
        for i in s[:]:
            if(arr.count(i)>1):
                s.remove(i)
        if(k>len(s)):
            return ""
        else:
            return s[k-1]