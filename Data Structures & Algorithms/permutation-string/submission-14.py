class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        cs=Counter(s1)
        for i in range(len(s2)):
            if Counter(s2[i:len(s1)+i]) ==cs:
                return True
        return False