class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict_s = {}
        dict_t = {}

        if len(s) != len(t):
            return False
        
        n = len(s)

        for i in range(n):

            if s[i] in dict_s:
                dict_s[s[i]] += 1
            else:
                dict_s[s[i]] = 1
            
            if t[i] in dict_t:
                dict_t[t[i]] += 1
            else:
                dict_t[t[i]] = 1

        if len(dict_s) != len(dict_t):
            return False

        for i in range(97, 123, 1):
            if (chr(i) in dict_s) and (chr(i) in dict_t) and (dict_s[chr(i)] != dict_t[chr(i)]):
                return False 

            if ((chr(i) not in dict_s) and (chr(i) in dict_t)) or ((chr(i) in dict_s) and (chr(i) not in dict_t)):
                return False
        
        return True

        