class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        n = len(nums)
        dict_nums = {}
        for i in range(n):
            if nums[i] in dict_nums:
                dict_nums[nums[i]] += 1
            else:
                dict_nums[nums[i]] = 1

        if n != len(dict_nums):
            return True
        else:
            return False