class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        duplicate_num_dict = {}
        for num in nums:
            if not duplicate_num_dict.get(num):
                 duplicate_num_dict[num] = 1
            else:
                return True
        return False
