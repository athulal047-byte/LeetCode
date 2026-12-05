class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        nums.sort()
        n=len(nums)
        ans=[]
        for i in range(n):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            for j in range(i+1,n):
                if j > i+1 and nums[j] == nums[j-1]:
                    continue
                low =j+1
                high = n-1
                while low < high:
                    summ = nums[low]+nums[high] + nums[i] + nums[j]
                    if summ ==target:
                        ans.append([nums[i],nums[j],nums[low],nums[high]])
                        low =low+1
                        high =high -1
                        while low < high and nums[low]==nums[low - 1]:
                            low = low + 1
                        while low < high and nums[high]==nums[high+1]:
                            high = high -1 
                    elif summ<target:
                        low = low +1
                    else:
                        high = high -1
        return ans

        