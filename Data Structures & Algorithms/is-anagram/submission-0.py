class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        # for char in set(s):
        #     if s.count(char) != t.count(char):
        #         return False
        # return True
        sdict = {}
        for i in s:
            if i not in sdict:
                sdict[i] = 1
            else:
                sdict[i] += 1
        tdict = {}
        for j in t:
            if j not in tdict:
                tdict[j] = 1
            else:
                tdict[j] += 1
        return sdict == tdict
