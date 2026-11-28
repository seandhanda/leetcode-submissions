class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsSet = set(nums)

        solution = 0

        for num in numsSet:
            if num-1 in numsSet:
                continue
            else:
                temp = 1
                while num in numsSet:
                    solution = max(solution, temp)
                    temp += 1
                    num += 1
        return solution



        #O(n) tme
        #O(n) space    