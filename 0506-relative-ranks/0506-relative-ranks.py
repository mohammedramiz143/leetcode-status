class Solution:
    def findRelativeRanks(self, score):
        s = sorted(score, reverse=True)
        d = {v: str(i+1) if i>2 else
             ["Gold Medal","Silver Medal","Bronze Medal"][i]
             for i,v in enumerate(s)}
        return [d[x] for x in score]
        