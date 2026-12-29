class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        countS, countT = {}, {}
        for i in range(len(s)):
            # 0 is the deafault. if key not in hash yet start with 0
            countS[s[i]] = 1 + countS.get(s[i], 0) 
            countT[t[i]] = 1 + countT.get(t[i], 0)

        # itterate through the key values
        for c in countS:
            if countS[c] != countT.get(c,0):
                return False
        return True

        # This is okay, but not as efficient as the hash map. 
        
        # if len(s) != len(t):
        #     return False

        # for char in s:
        #     if char not in t:
        #         return False
        #     # replace the first occurance of the char
        #     t = t.replace(char, "", 1)
        
        # if t == "":
        #     return True
        # return False