class Solution:
    def reconstructQueue(self, people: list[list[int]]) -> list[list[int]]:
        for i in range(len(people)):
            people[i][0]=-people[i][0]
        people.sort()
        for i in range(len(people)):
            people[i][0]=-people[i][0]
        ans=[]
        for i in range(len(people)):
            k=people[i][1]
            ans.insert(k,people[i])
        return ans