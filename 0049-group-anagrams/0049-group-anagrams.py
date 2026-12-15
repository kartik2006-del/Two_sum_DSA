class Solution(object):
    def groupAnagrams(self, strs):
        group={}
        for i in strs:
            keyword="".join(sorted(i))
            if keyword not in group:
                group[keyword]=[]
            group[keyword].append(i)
        return group.values()
