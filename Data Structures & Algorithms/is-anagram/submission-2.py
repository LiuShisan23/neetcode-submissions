class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s = sorted(s)
        t = sorted(t)
        if len(s) == len(t):
            if Counter(s) == Counter(t):
                return True
        return False