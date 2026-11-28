class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = defaultdict(list)


        for s in strs:
            entry = [0] * 26
            for c in s:
                index = ord(c) - ord("a")
                entry[index] += 1
            map[tuple(entry)].append(s)
        return list(map.values())

        #O(n*k) time
        #O(n) space








        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
