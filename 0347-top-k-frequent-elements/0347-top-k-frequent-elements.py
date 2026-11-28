class Solution(object):
    def topKFrequent(self, nums, k):
        import heapq
        freq={}
        for i in range(len(nums)):
            if nums[i] in freq:
                freq[nums[i]]+=1
            else:
                freq[nums[i]]=1
        heap=[]
        for j in freq:
            heapq.heappush(heap,(freq[j],j))
            while len(heap)>k:
                heapq.heappop(heap)
        return [num for freq, num in heap]
        