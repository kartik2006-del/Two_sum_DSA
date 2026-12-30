class Solution(object):
    def sortColors(self, nums):
        freq={}
        idx=0
        for i in nums:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        for color in range(3):
            for j in range(freq.get(color,0)):
                nums[idx]=color
                idx+=1