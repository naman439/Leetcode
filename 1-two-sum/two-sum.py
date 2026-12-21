class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        mp = {}

        for i in range(n):
            left = target - nums[i]
            if(left in mp):
                return [mp[left], i]
            
            mp[nums[i]] = i

        return []