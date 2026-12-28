class Solution(object):
    def subarraySum(self, nums, k):
        freq={0:1}
        prefix=0
        count=0
        for i in range(len(nums)):
            prefix+=nums[i]
            needed=prefix-k
            if needed in freq:
                count+=freq[needed]
            if prefix in freq:
                freq[prefix]+=1
            else:
                freq[prefix]=1
        return count
