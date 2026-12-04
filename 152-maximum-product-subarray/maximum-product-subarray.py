class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        res =max(nums)
        currmin, currmax = 1,1

        for n in nums:
            if n==0:
                currmin,currmax=1,1
                continue
            tmp =currmax
            currmax = max(n * currmax,n * currmin,n )
            currmin = min(n * tmp,n * currmin,n)
            res = max(currmax,currmin, res)
        
        return res

            
        