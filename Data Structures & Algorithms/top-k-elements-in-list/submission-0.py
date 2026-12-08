class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        my_set = set(nums)
        my_dict = dict.fromkeys(my_set, 0)
        for i in nums:
            my_dict[i] += 1
        sorted_nums = sorted(my_dict, key=my_dict.get)
        return list(sorted_nums[-k:])