class Solution:
    def maxDifference(self, s: str) -> int:
        c=Counter(s)
        om,em=0,len(s)
        for cn in c.values():
            if cn&1:
                om=max(om,cn)
            else:
                em=min(em,cn)
        return om-em