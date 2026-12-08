class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        total =0
        dict ={ }
        count =0
        
        for i in range(len(nums)):
            total += nums[i]
            if total == k:
                count += 1

            if (total - k ) in dict:
                count +=  dict[total - k]

            if total in dict:
                dict[total] += 1
            else:
                dict[total] = 1
        return count



        