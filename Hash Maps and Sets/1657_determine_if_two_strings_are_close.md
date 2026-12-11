# 1657. Determine if Two Strings Are Close — Medium — Hash Map

```python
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
```
<img width="1915" height="914" alt="image" src="https://github.com/user-attachments/assets/6f4404bb-2ec9-42df-8972-b8a3f07051a1" />

## 1. Problem in my own words

Determine whether the given two strings are close strings. Close strings are strings that can go through two operations. The first one is swapping characters while the second is transforming every occurrence of one existing character into another existing character, and doing the same with the other character.

## 2. Key idea / pattern

I used dictionaries to hold the frequencies of the characters. Then I checked whether the keys and values despite the order, are the same in both strings to return True. I returned False if the two strings weren’t the same in length and if the keys and values of their frequency dictionaries wasn’t the same.

## 3. Step-by-step approach

a. Check if the length of characters of the two strings are equal. If they aren’t equal, return False without no further steps.

b. Create two dictionaries dct1 and dct2.

c. Use two for loops to store the frequencies of characters in word1 and word2, in dct1 and dct2 respectively.

d. Return true if both the dictionary keys and values of word1 and word2 are the same, return False otherwise.

## 4. Walkthrough

Given word1 = "cabbba" and word2 = "abbccc", we first check whether both words have the same length. Since both contain 6 characters, we continue. Next, we create two dictionaries to count the frequency of each character. For word1, the frequency dictionary is {'c': 1, 'a': 1, 'b': 3}. For word2, the frequency dictionary is {'a': 1, 'b': 2, 'c': 3}. We then compare the keys of both dictionaries. Both contain a, b, and c, so this condition is satisfied. Next, we sort the dictionary values to compare the frequency distributions regardless of their original order. For word1, the sorted frequencies are [1, 1, 3], while for word2, they are [1, 2, 3]. Since the sorted frequencies are different, the function returns False.

## 5. Complexity

The Time Complexity becomes O(nlogn) since the for loops we used to store frequencies have O(n) time but the sorted function we used at the end for the values has O(nlogn) time complexity. For time complelxity we use the bigger time which is O(nlogn). The Space complexity becomes O(n) because we used dictionaries to store the frequencies and that is an additional data structure.

## 6. Edge cases

The edge cases are words with different lengths, identical words, completely different characters, same characters with different frequency distributions, same frequency distributions in different orders and words containing only one distinct character.

## 7. Attempts and mistakes

I initially attempted to compare the dictionary values without sorting them, but I then realized that the comparison for dictionary values is order sensitive. So I sorted the array to fix the problem.
