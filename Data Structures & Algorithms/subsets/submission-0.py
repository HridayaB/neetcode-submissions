class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        resultList = []
        subsetList = []

        def dfs(i):
            if i >= len(nums):
                resultList.append(subsetList.copy())
                return

            subsetList.append(nums[i])
            dfs(i + 1)

            subsetList.pop()
            dfs(i + 1)
        
        dfs(0)
        return resultList
        
        