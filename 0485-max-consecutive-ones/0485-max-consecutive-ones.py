class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        curr=0
        best=0
        for i in range(len(nums)):
            if nums[i]==1:
                curr+=1
            else:
                curr=0
            best=max(curr,best)
        return best