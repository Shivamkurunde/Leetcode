class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        i = 0
        j = 0
        k = 0
        s = ""
        
        while k < ( len(word1) + len(word2) ):
            if i < len(word1):
                s += word1[i]
                i += 1
                k += 1

                
            if j < len(word2):
                s += word2[j]
                j += 1
                k += 1

        return str(s)