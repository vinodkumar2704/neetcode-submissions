class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sl = len(s)
        tl = len(t)
        if sl != tl : return False
        if (len(set(s))) != (len(set(t))) : return False
        d={}
        for i in range(sl):
            d[s[i]] = d.get(s[i],0) +1 
            d[t[i]] = d.get(t[i],0) - 1
        for v in d.values():
            if v != 0 :
                return False
        return True


        