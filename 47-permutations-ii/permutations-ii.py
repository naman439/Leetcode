
class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        nums.sort()

        res = []
        ans = []
        used = [False] * len(nums)

        def solve():
            if len(ans) == len(nums):
                res.append(ans.copy())
                return

            for i in range(len(nums)):

                if used[i]:
                    continue

                # Skip duplicate elements
                if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                    continue

                used[i] = True
                ans.append(nums[i])

                solve()

                ans.pop()
                used[i] = False

        solve()
        return res
