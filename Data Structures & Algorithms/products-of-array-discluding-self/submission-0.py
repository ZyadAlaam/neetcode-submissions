class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = 1
        right = 1
        temp = []
        for i in range(len(nums)):
            temp.append(left)
            left *= nums[i]
        for i in range(len(nums) - 1, -1, -1):
            temp[i] *= right
            right *= nums[i]
        return temp