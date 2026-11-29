class Solution(object):
    def merge(self, intervals):
        intervals.sort(key=lambda x:x[0])
        merge=[]
        for current in intervals:
            if not merge:
                merge.append(current)
                continue
            if current[0]<=merge[-1][1]:
                merge[-1][1]=max(merge[-1][1],current[1])
            else:
                merge.append(current)
        return merge

        