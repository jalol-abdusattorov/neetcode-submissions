class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dct = {}

        for i, num in enumerate(nums):
            dct[num] = i

        for i, num in enumerate(nums):
            difference = target - num

            if difference in dct and dct[difference] != i:
                return [i, dct[difference]]