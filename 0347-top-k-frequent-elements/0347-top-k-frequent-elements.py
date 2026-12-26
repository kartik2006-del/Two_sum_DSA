class Solution(object):
    def topKFrequent(self, nums, k):
        import heapq
        heap=[]
        freq={}
        for i in nums:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        for num,count in freq.items():
            heapq.heappush(heap,(count,num))
            while len(heap)>k:
                heapq.heappop(heap)
        return [num for freq,num in heap]
        
