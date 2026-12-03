class Solution(object):
    def searchRange(self, nums, target):
        first=-1
        l=0
        r=len(nums)-1
        while r>=l:
            mid=(l+r)//2
            if nums[mid]==target:
                first=mid
                r=mid-1
            elif nums[mid]>target:
                r=mid-1
            else:
                l=mid+1
        last=-1
        low=0
        high=len(nums)-1
        while high>=low:
            mid=(low+high)//2
            if nums[mid]==target:
                last=mid
                low=mid+1
            elif nums[mid]>target:
                high=mid-1
            else:
                low=mid+1
        return [first,last]
