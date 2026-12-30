class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_dict = {}
        for i in range(len(nums)):
            if nums[i] not in num_dict:
                num_dict[nums[i]] = i
            diff = target - nums[i]
            if diff in num_dict and num_dict[diff] != i:
                if num_dict[diff] > i:
                    return [i, num_dict[diff]]
                else:
                    return [num_dict[diff], i]
