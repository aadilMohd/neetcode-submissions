class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        nums = [-m for m in nums]
        min_heap = []
        for num in nums:
            heapq.heappush(min_heap, num)
            
        ans = 0
        while k > 0:
            ans = heapq.heappop(min_heap)
            k -= 1
            
        return -ans