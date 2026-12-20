class Solution(object):
    def runningSum(self, nums):
        arr=[]
        total=0
        for i in range(len(nums)):
            total+=nums[i]
            arr.append(total)
        return arr
        