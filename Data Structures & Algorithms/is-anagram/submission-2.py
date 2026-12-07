class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen={}
        seen2={}
        for i in s:
            seen[i] = seen.get(i,0)+1
        for j in t:
            seen2[j] = seen2.get(j,0)+1
        if len(s) != len(t):
            return False
        for key,values in seen.items():
            if seen2.get(key) != values:
                return False
        return True