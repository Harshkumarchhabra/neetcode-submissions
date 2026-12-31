class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        heap=[(-c,n) for n,c in Counter(nums).items()]
        heapq.heapify(heap)
        res=[]
        while k>0:
            res.append(heapq.heappop(heap)[1])
            k-=1
        return res