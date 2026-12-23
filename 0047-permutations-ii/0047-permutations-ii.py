class Solution(object):
    def permuteUnique(self, nums):
        result = []
        path = []
        nums.sort()
        visited = [False] * len(nums)
        def backtrack(path):
            if len(path) == len(nums):
                result.append(path[:])
                return

            for i in range(len(nums)):
                if visited[i]:
                    continue

                if i > 0 and nums[i] == nums[i-1] and not visited[i-1]:
                    continue

                visited[i] = True
                path.append(nums[i])

                backtrack(path)

                path.pop()
                visited[i] = False

        backtrack([])
        return result
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        