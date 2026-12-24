class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dct = {}

        for num in nums:
            if num not in dct:
                dct[num] = 1
            else:
                dct[num] += 1

        return [i for i in dict(sorted(dct.items(), key=lambda x: x[1], reverse=True))][:k]