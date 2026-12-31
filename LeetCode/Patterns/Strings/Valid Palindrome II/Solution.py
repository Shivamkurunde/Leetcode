class Solution(object):
    def validPalindrome(self, s):
        if s[:len(s)//2] == s[len(s)//2+1:]:
            return True


        def isPal(t):
            i = 0
            j = len(t)-1
            while i < j:
                if t[i] != t[j]:
                    return False
                i += 1
                j -= 1

            return True

        i = 0
        j = len(s)-1
        while i < j:
            if s[i] != s[j]:
                if isPal(s[:i] + s[i+1:]) or isPal(s[:j] + s[j+1:]):
                   return True
            i += 1
            j -= 1              
            

        return False
        