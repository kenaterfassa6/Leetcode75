class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = "aeiou"
        maxcount = 0
        count = 0
        for i in range(k):
            if s[i] in vowels:
                count += 1
        maxcount = count
        for j in range(1,len(s)-k+1):
            if s[j-1] in vowels:
                count -= 1
            if s[j+k-1] in vowels:
                count += 1
            maxcount=max(count,maxcount)
        return maxcount
