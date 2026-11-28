class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {} # value : index

        for i in range(len(nums)):
            need = target - nums[i]
            if need in seen:
                return [seen[need], i]
            elif nums[i] not in seen:
                seen[nums[i]] = i
        #O(n) time
        #O(n) space