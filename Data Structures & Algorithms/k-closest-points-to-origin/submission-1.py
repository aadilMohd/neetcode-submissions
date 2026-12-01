class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        h = []

        for x,y in points:
            d = x**2 + y**2
            h.append([d,x,y])
    
        heapq.heapify(h)
        res = []
        while(k>0):
            d,x,y = heapq.heappop(h)
            res.append([x,y])
            k-=1
        return res
