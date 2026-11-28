class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {} # num : count
        for num in nums:
            freq[num] = freq.get(num,0) + 1
        
        sorted = [[] for _ in range(len(nums)+1)]
        
        for key in freq:
            sorted[freq[key]].append(key)
        

        solution = []
        while k:
            for num in sorted.pop():
                if k == 0:
                    break
                solution.append(num)
                k -= 1
        #  for bucket in reverse(sorted):
        #     for num in bucket:
        #         solution.append(num)
        #         if len(solution) == k:
        #             return solution
        return solution
        #O(n) time
        #O(n) space


       