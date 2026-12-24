class Solution(object):
    def groupAnagrams(self, strs):
        group={}
        for word in strs:
            keyword="".join(sorted(word))
            if keyword not in group:
                group[keyword]=[]
            group[keyword].append(word)
        return group.values()
