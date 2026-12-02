class Solution:
    def reverseVowels(self, s: str) -> str:
        lst = []
        for i in s:
            if i.lower() in "aeiou":
                lst.append(i)

        lst.reverse()
        idx = 0
        newstr = ""

        for i in range(len(s)):
            if s[i].lower() in "aeiou":
                newstr += lst[idx]
                idx += 1
            else:
                newstr += s[i]

        return newstr
