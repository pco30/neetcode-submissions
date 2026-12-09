# class Solution:
#     def findTargetSumWays(self, nums: List[int], target: int) -> int:

#         def rec(i, total):
#             if i ==len(nums):
#                 return  total == target

#             return (rec(i + 1, total + nums[i]) + rec(i + 1, total - nums[i]))

#         return rec(0, 0)

class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = defaultdict(int)
        dp[0] = 1

        for num in nums:
            next_dp = defaultdict(int)
            for total, count in dp.items():
                next_dp[total + num] += count
                next_dp[total - num] += count
            dp = next_dp

        return dp[target]