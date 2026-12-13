class Solution:
    def replaceDigits(self, s: str) -> str:
        i = 0
        j = 1
        res = []
        l = len(s)
        while j < l:
            res.append(s[i])
            res.append(chr(ord(s[i]) + int(s[j]))) 
            i += 2
            j += 2
        if i == l-1:
            res.append(s[i])
        return "".join(res)