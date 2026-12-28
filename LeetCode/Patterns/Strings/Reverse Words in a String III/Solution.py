class Solution:
    def reverseWords(self, s: str) -> str:
        L = s.split()
        new_list = []
        for i in range(len(L)):
            t = list(L[i])
            j = 0
            k = len(t)-1
            while j < k:
                t[j],t[k] = t[k],t[j]
                j += 1
                k -= 1
            new_list.append(t)

        ans = ""
        for i in range(len(new_list)):
            ans += "".join(new_list[i]) 
            if i < len(new_list)-1:
                ans += " "
                        

        return ans
        

