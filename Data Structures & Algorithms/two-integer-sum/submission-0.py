class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}
        for i, num in enumerate(nums):
            find = target - num
            if find not in d:
                d[num] = i
            else:
                return [d[find], i]