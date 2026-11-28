class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        mapS = [0] * 26
        for c in s:
            index = ord(c) - ord("a")
            mapS[index] += 1
        
        for c in t:
            index = ord(c) - ord("a")
            if mapS[index] == 0:
                return False
            mapS[index] -= 1
        
        return True

        #O(n) time
        #O(1) space
                 