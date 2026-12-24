class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        ms , curr = nums[0], 0

        for num in nums:
            if curr < 0:
                curr = 0
            curr += num
            ms = max(ms,curr)

        return ms

           
            
        