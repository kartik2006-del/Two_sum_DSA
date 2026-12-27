class Solution(object):
    def twoSum(self, nums, target):
        seen={}
        for num in range(len(nums)):
            need=target-nums[num]
            if need in seen:
                return [seen[need],num]
            seen[nums[num]]=num
        