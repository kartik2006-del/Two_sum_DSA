class Solution(object):
    def insert(self, intervals, newInterval):
        result = []
        for current in intervals:
            if current[1] < newInterval[0]:
                result.append(current)
            elif current[0] <= newInterval[1]:
                newInterval[0] = min(current[0], newInterval[0])
                newInterval[1] = max(current[1], newInterval[1])
            else:
                result.append(newInterval)
                newInterval = current
        result.append(newInterval)
        return result