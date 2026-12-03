class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if len(nums) < 2:
            return False
        temp = set(nums)
        if (len(nums) == len(set(nums))):
            return False
        return True