class Solution:
    def rob(self, nums: List[int]) -> int:
        
        def helper(i):
            if i>=len(nums):
                return 0

            take=nums[i]+helper(i+2)
            
            notTake = helper(i + 1)
            return max(take, notTake)

        return helper(0)