class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indice = {}
        for i, num in enumerate(nums):
            indice[num] = i
        for i, num in enumerate(nums):
            diff = target - num
            if diff in indice and indice[diff] != i:
                return [i, indice[diff]]
        return []   