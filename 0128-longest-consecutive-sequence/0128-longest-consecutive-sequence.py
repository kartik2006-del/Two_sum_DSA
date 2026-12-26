class Solution(object):
    def longestConsecutive(self, nums):
        s=set(nums)
        max_count=0
        for num in s:
            if num-1 not in s:
                current=num
                count=1
                while current+1 in s:
                    current+=1
                    count+=1
                max_count=max(max_count,count)
        return max_count
        