class Solution:
    def rob(self, nums: List[int]) -> int:
        dp={}
        def helper(i):
            if i>=len(nums):
                return 0

            if i in dp:
                return dp[i]

            take=nums[i]+helper(i+2)

            notTake = helper(i + 1)

            dp[i]= max(take, notTake)

            return dp[i]

        return helper(0)