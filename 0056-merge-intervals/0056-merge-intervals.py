class Solution(object):
    def merge(self, intervals):
        intervals.sort(key=lambda x:x[0])
        merge=[]
        for curr in intervals:
            if not merge:
                merge.append(curr)
                continue
            if curr[0]<=merge[-1][1]:
                merge[-1][1]=max(curr[1],merge[-1][1])
            else:
                merge.append(curr)
        return merge
