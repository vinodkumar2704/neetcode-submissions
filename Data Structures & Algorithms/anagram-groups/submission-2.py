class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        n = len(strs)
        if n == 1 : return [strs]
        d = {}
        for i in range(n):
            k = "".join(sorted(strs[i]))
            if k not in d: 
                d[k] = [strs[i]]
            else : 
                d.get(k).append(strs[i])
        return list(d.values())