class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        uniqueNumsSet = set(nums)
        if len(uniqueNumsSet) != len(nums):
            return True
        return False