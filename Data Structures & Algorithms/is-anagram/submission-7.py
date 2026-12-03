class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_letters = list(s)
        t_letters = list(t)
        s_unique = {}
        t_unique = {}
        for i in s_letters:
            if i in s_unique:
                s_unique[i] += 1
            else:
                s_unique[i] = 1
        for i in t_letters:
            if i in t_unique:
                t_unique[i] += 1
            else:
                t_unique[i] = 1
        return t_unique == s_unique

            


        