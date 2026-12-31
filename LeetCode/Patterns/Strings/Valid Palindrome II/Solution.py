class Solution(object):
    def validPalindrome(self, s):
        def isPal(t):
            i = 0
            j = len(t)-1
            while i < j:
                if t[i] != t[j]:
                    return False
                i += 1
                j -= 1

            return True


        for i in range(len(s)):
           t =   s[:i] + s[i+1:] 
           if isPal(t):
            return True

        return False
        