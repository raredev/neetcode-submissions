class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Sol 1: has On^2 time complexity
        for i in range(len(nums)):
            j = i + 1
            while j < len(nums):
                if nums[i] + nums[j] == target:
                    return [i, j]
                else:
                    j += 1
        # dict_set = {}
        # for i in range(len(nums)):
        #     dict_set[nums[i]] = i
        #     diff = target - nums[i]
        #     if diff in dict_set and diff != nums[i]:
        #         if dict_set[nums[i]] < dict_set[diff]:
        #             return [dict_set[nums[i]], dict_set[diff]]
        #         return [dict_set[diff], dict_set[nums[i]]]
