class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        num_count_dict = {}
        for num in nums:
            if not num_count_dict.get(num, 0):
                num_count_dict[num] = num_count_dict.get(num, 0) + 1
            else:
                return True
        return False
