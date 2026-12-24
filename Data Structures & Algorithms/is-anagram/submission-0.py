from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_map = {}
        t_map = {}

        if len(s) != len(t):
            return False

        # for i in range(len(s)):

            # if s[i] in s_map:
            #     val = s_map[s[i]] 
            #     val += 1
            #     s_map[s[i]] = val
            # else:
            #     s_map[s[i]] = 1

            # if t[i] in t_map:
            #     val = t_map[t[i]] 
            #     val += 1
            #     t_map[s[i]] = val
            # else:
            #     t_map[t[i]] = 1

        s_map = Counter(s)
        t_map = Counter(t)

        for s_key, s_val in s_map.items():

            if s_key in t_map:
                if s_val != t_map[s_key]:
                    return False
            else:
                return False
        return True
                    

            
            
