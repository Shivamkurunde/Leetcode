class Solution:

    def reversePrefix(self, word: str, ch: str) -> str:
        try:
            idx = word.index(ch)
            t = list(word[:idx+1])
            ans = []
            for i in range(len(t)//2):
                t[i],t[idx-i] = t[idx-i],t[i]

            ans = t + list(word[idx+1:])

            L = "".join(ans)
            return L


        except ValueError:
            return word

        
        