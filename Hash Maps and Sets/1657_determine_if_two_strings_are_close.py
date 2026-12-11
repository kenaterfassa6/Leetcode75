class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        if len(word1) != len(word2):
            return False

        dct1 = {}
        dct2 = {}

        for i in word1:
            if i in dct1:
                dct1[i] += 1
            else:
                dct1[i] = 1

        for j in word2:
            if j in dct2:
                dct2[j] += 1
            else:
                dct2[j] = 1

        if sorted(dct1.values()) == sorted(dct2.values()) and dct1.keys() == dct2.keys():
            return True
        else:
            return False
