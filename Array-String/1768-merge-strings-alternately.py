class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        result = ""
        for i in range(len(word1)):
            result += word1[i]
            if i<len(word2):
                result += word2[i]


        if len(word2)>len(word1):
            len1 = len(word1)
            result += word2[len1:]
        return result
            
