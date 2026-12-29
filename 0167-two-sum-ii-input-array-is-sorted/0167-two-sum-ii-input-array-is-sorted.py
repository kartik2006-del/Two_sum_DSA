class Solution(object):
    def twoSum(self, numbers, target):
        l=0
        r=len(numbers)-1
        while r>l:
            num=numbers[r]+numbers[l]
            if num==target:
                return[l+1,r+1]
            elif num>target:
                r-=1
            else:
                l+=1