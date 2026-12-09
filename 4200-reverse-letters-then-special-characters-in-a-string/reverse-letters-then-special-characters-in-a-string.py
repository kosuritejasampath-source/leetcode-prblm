class Solution:
    def reverseByType(self, s: str) -> str:
        alpha=[]
        spcl=[]
        for ch in s:
            if ch.isalpha():
                alpha.append(ch)
            else:
                spcl.append(ch)
        alpha.reverse()
        spcl.reverse()
        i=0
        j=0
        result=[]
        for ch in s:
            if ch.isalpha():
                result.append(alpha[i])
                i+=1
            else:
                result.append(spcl[j])
                j+=1
        return ''.join(result)