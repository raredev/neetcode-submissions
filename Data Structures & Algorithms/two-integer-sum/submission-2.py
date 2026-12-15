class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            j = i + 1
            diff = target - nums[i]
            while j < len(nums):
                if diff == nums[j]:
                    return [i, j]
                j += 1
