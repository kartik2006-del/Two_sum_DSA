class Solution(object):
    def topKFrequent(self, nums, k):
        import heapq
        freq={}
        for i in range(len(nums)):
            if nums[i] in freq:
                freq[nums[i]]+=1
            else:
                freq[nums[i]]=1
        arr=[]
        for i in freq:
            heapq.heappush(arr,(freq[i],i))
            while len(arr)>k:
                heapq.heappop(arr)
        return [num for freq,num in arr]

        
        