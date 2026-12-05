class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        current = 0
        for i in range(len(t)):
            if current<len(s) and t[i]==s[current]:
                current += 1
        if current == len(s):
            return True
        else:
            return False
