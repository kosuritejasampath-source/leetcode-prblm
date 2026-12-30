from collections import Counter
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        s=[]
        freq=Counter(bulbs)
        for key,value in freq.items():
            if(value%2!=0):
                s.append(key)
        return sorted(s)